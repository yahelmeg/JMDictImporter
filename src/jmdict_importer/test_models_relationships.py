from typing import Any, cast

from sqlalchemy import func
from sqlalchemy.orm import QueryableAttribute, selectinload
from sqlmodel import Session, col, select
from tqdm import tqdm

from jmdict_importer.database import engine
from jmdict_importer.models import Entry, Kana, Kanji, Sense

BATCH_SIZE = 500


def relationship_attribute(attribute: Any) -> QueryableAttribute[Any]:
    """Cast a SQLModel relationship to QueryableAttribute to satisfy the type checker."""
    return cast(QueryableAttribute[Any], attribute)


def test_relationships() -> None:
    checked = 0
    sense_load = selectinload(relationship_attribute(Entry.sense))
    options = (
        selectinload(relationship_attribute(Entry.kanji)).selectinload(relationship_attribute(Kanji.senses)),
        selectinload(relationship_attribute(Entry.kana)).selectinload(relationship_attribute(Kana.senses)),
        sense_load.selectinload(relationship_attribute(Sense.glosses)),
        sense_load.selectinload(relationship_attribute(Sense.part_of_speech)),
        sense_load.selectinload(relationship_attribute(Sense.fields)),
        sense_load.selectinload(relationship_attribute(Sense.dialects)),
        sense_load.selectinload(relationship_attribute(Sense.misc)),
        sense_load.selectinload(relationship_attribute(Sense.kanji)).selectinload(relationship_attribute(Kanji.senses)),
        sense_load.selectinload(relationship_attribute(Sense.kana)).selectinload(relationship_attribute(Kana.senses)),
    )

    with Session(engine) as session:
        total_count = session.exec(select(func.count()).select_from(Entry)).one()

        for offset in tqdm(
            range(0, total_count, BATCH_SIZE),
            desc="Testing relationships",
            unit="batch",
        ):
            entries = session.exec(
                select(Entry)
                .order_by(col(Entry.id))
                .offset(offset)
                .limit(BATCH_SIZE)
                .options(*options)
            ).all()

            for entry in entries:
                for kanji in entry.kanji:
                    assert kanji.entry_id == entry.id

                for kana in entry.kana:
                    assert kana.entry_id == entry.id

                for sense in entry.sense:
                    assert sense.entry_id == entry.id

                    for gloss in sense.glosses:
                        assert gloss.sense_id == sense.id

                    for tags in (
                        sense.part_of_speech,
                        sense.fields,
                        sense.dialects,
                        sense.misc,
                    ):
                        for tag in tags:
                            assert tag.id is not None

                    for kanji in sense.kanji:
                        assert sense in kanji.senses

                    for kana in sense.kana:
                        assert sense in kana.senses

                checked += 1

            session.expunge_all()

    assert checked == total_count, f"Checked {checked} of {total_count} entries"
    print(f"\nSuccessfully checked {checked} entries!")


if __name__ == "__main__":
    test_relationships()