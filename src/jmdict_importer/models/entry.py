from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .kanji import Kanji
    from .kana import Kana
    from .sense import Sense


class Entry(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    entry_id: int = Field(index=True, unique=True)

    kanji: list["Kanji"] = Relationship(back_populates="entry")
    kana: list["Kana"] = Relationship(back_populates="entry")
    sense: list["Sense"] = Relationship(back_populates="entry")
