
from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

from .links import KanjiTagLink, KanjiKanaLink, KanjiSenseLink

if TYPE_CHECKING:
    from .entry import Entry
    from .kana import Kana
    from .sense import Sense
    from .tag import Tag


class Kanji(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    text: str = Field(index=True)
    common: bool = Field(default=False)

    entry_id: int = Field(foreign_key="entry.id", index=True)
    entry: "Entry" = Relationship(back_populates="kanji")

    tags: list["Tag"] = Relationship(
        back_populates="kanji",
        link_model=KanjiTagLink
    )
    kana: list["Kana"] = Relationship(
        back_populates="kanji",
        link_model=KanjiKanaLink
    )
    senses: list["Sense"] = Relationship(
        back_populates="kanji",
        link_model=KanjiSenseLink
    )
