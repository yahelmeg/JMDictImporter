from tqdm import tqdm
import json
from pathlib import Path

from sqlmodel import Session, select

from jmdict_importer.database import create_db_and_tables, engine
from jmdict_importer.models import Entry, Kanji, Kana, Sense, Gloss, Tag


PROJECT_ROOT = Path(__file__).resolve().parents[2]
JMDICT_PATH = PROJECT_ROOT / "data" / "jmdict.json"

BATCH_SIZE = 1000

def resolve_forms(forms, restrictions):
    if "*" in restrictions:
        return forms

    allowed = set(restrictions)
    return [form for form in forms if form.text in allowed]


def get_tags(tag_names, tags_by_name):
    return [tags_by_name[name] for name in dict.fromkeys(tag_names)]


def import_tags(session: Session, source_tags: dict) -> dict:
    existing_tags = {
        tag.name: tag
        for tag in session.exec(select(Tag)).all()
    }

    for name, definition in source_tags.items():
        if name not in existing_tags:
            session.add(Tag(name=name, definition=definition))

    session.commit()

    return {
        tag.name: tag
        for tag in session.exec(select(Tag)).all()
    }


def import_entry(session: Session, word: dict, tags_by_name: dict) -> Entry:

    entry = Entry(entry_id=int(word["id"]))

    session.add(entry)
    session.flush()

    if entry.id is None:
        raise RuntimeError("Failed to generate Entry ID")

    kanji_forms = [
        Kanji(
            text=item["text"],
            common=item["common"],
            entry_id=entry.id,
            tags=get_tags(item.get("tags", []), tags_by_name),
        )
        for item in word.get("kanji", [])
    ]

    session.add_all(kanji_forms)

    kana_forms = [
        Kana(
            text=item["text"],
            common=item["common"],
            entry_id=entry.id,
            tags=get_tags(item.get("tags", []), tags_by_name),
        )
        for item in word.get("kana", [])
    ]

    session.add_all(kana_forms)

    for kana_data, kana in zip(word.get("kana", []), kana_forms):
        kana.kanji = resolve_forms(
            kanji_forms,
            kana_data.get("appliesToKanji", ["*"]),
        )


    for sense_data in word.get("sense", []):
        sense = Sense(
            entry_id=entry.id,
            part_of_speech=get_tags(
                sense_data.get("partOfSpeech", []),
                tags_by_name,
            ),
            fields=get_tags(
                sense_data.get("field", []),
                tags_by_name,
            ),
            dialects=get_tags(
                sense_data.get("dialect", []),
                tags_by_name,
            ),
            misc=get_tags(
                sense_data.get("misc", []),
                tags_by_name,
            ),
            kanji=resolve_forms(
                kanji_forms,
                sense_data.get("appliesToKanji", ["*"]),
            ),
            kana=resolve_forms(
                kana_forms,
                sense_data.get("appliesToKana", ["*"]),
            ),
        )

        session.add(sense)
        session.flush()

        if sense.id is None:
            raise RuntimeError("Failed to generate Sense ID")

        glosses = [
            Gloss(
                lang=gloss.get("lang"),
                gender=gloss.get("gender"),
                type=gloss.get("type"),
                text=gloss["text"],
                sense_id=sense.id,
            )
            for gloss in sense_data.get("gloss", [])
        ]

        session.add_all(glosses)

    return entry


def main():
    if not JMDICT_PATH.exists():
        raise FileNotFoundError(f"JMdict file not found in: {JMDICT_PATH}")

    with JMDICT_PATH.open(encoding="utf-8") as file:
        dictionary = json.load(file)

    source_tags = dictionary["tags"]
    words = dictionary["words"]

    print(f"Source tags: {len(source_tags)}")
    print(f"Source entries: {len(words)}")

    create_db_and_tables()

    with Session(engine) as session:
        tags_by_name = import_tags(session, source_tags)

        existing_ids = set(
            session.exec(select(Entry.entry_id)).all()
        )

        imported = 0
        skipped = 0

        for word in tqdm(words, desc="Importing JMdict", unit="entry"):
            jmdict_id = int(word["id"])

            if jmdict_id in existing_ids:
                skipped += 1
                continue

            import_entry(session, word, tags_by_name)
            existing_ids.add(jmdict_id)

            imported += 1

            if imported % BATCH_SIZE == 0:
                session.commit()
                tqdm.write(f"Imported {imported} entries...")

        session.commit()

    print("\nImport finished!")
    print(f"Imported entries: {imported}")
    print(f"Skipped existing entries: {skipped}")


if __name__ == "__main__":
    main()
