from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

from .links import KanaTagLink, KanjiKanaLink, KanaSenseLink

if TYPE_CHECKING:
    from .entry import Entry
    from .kanji import Kanji
    from .sense import Sense
    from .tag import Tag


class Kana(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    text: str = Field(index=True)
    common: bool = Field(default=False)

    entry_id: int = Field(foreign_key="entry.id", index=True)
    entry: "Entry" = Relationship(back_populates="kana")

    tags: list["Tag"] = Relationship(
        back_populates="kana",
        link_model=KanaTagLink
    )
    kanji: list["Kanji"] = Relationship(
        back_populates="kana",
        link_model=KanjiKanaLink
    )
    senses: list["Sense"] = Relationship(
        back_populates="kana",
        link_model=KanaSenseLink
    )
