from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

from .links import KanjiSenseLink, KanaSenseLink, SenseDialectLink, SenseFieldLink, SenseMiscLink, SensePartOfSpeechLink

if TYPE_CHECKING:
    from .entry import Entry
    from .kanji import Kanji
    from .kana import Kana
    from .tag import Tag
    from .gloss import Gloss


class Sense(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    entry_id: int = Field(foreign_key="entry.id", index=True)
    entry: "Entry" = Relationship(back_populates="sense")

    part_of_speech: list["Tag"] = Relationship(
        link_model=SensePartOfSpeechLink
    )
    fields: list["Tag"] = Relationship(
        link_model=SenseFieldLink
    )
    dialects: list["Tag"] = Relationship(
        link_model=SenseDialectLink
    )
    misc: list["Tag"] = Relationship(
        link_model=SenseMiscLink
    )

    kanji: list["Kanji"] = Relationship(
        back_populates="senses",
        link_model=KanjiSenseLink
    )
    kana: list["Kana"] = Relationship(
        back_populates="senses",
        link_model=KanaSenseLink
    )
    glosses: list["Gloss"] = Relationship(back_populates="sense")