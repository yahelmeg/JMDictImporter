
from sqlmodel import Session, delete

from jmdict_importer.database import engine
from jmdict_importer.models import (
    Entry,
    Kanji,
    Kana,
    Sense,
    Gloss,
    Tag,
)

from jmdict_importer.models.links import (
    KanjiTagLink,
    KanaTagLink,
    KanjiKanaLink,
    KanjiSenseLink,
    KanaSenseLink,
    SensePartOfSpeechLink,
    SenseFieldLink,
    SenseDialectLink,
    SenseMiscLink,
)


def clear_database():
    with Session(engine) as session:

        for link_model in [
            KanjiTagLink,
            KanaTagLink,
            KanjiKanaLink,
            KanjiSenseLink,
            KanaSenseLink,
            SensePartOfSpeechLink,
            SenseFieldLink,
            SenseDialectLink,
            SenseMiscLink,
        ]:
            session.exec(delete(link_model))

        for model in [Gloss, Sense, Kanji, Kana, Entry, Tag]:
            session.exec(delete(model))

        session.commit()

    print("Database cleared successfully.")


if __name__ == "__main__":
    confirmation = input(
        "This will delete ALL JMdict data. Type 'yes' to continue: "
    )

    if confirmation == "yes":
        clear_database()
    else:
        print("Cancelled.")
