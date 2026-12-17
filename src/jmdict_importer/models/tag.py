
from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

from .links import KanjiTagLink, KanaTagLink

if TYPE_CHECKING:
    from .kanji import Kanji
    from .kana import Kana


class Tag(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    definition: str

    kanji: list["Kanji"] = Relationship(
        back_populates="tags",
        link_model=KanjiTagLink
    )
    kana: list["Kana"] = Relationship(
        back_populates="tags",
        link_model=KanaTagLink
    )

