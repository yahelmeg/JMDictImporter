from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .sense import Sense


class Gloss(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    lang: str | None = None
    gender: str | None = None
    type: str | None = None
    text: str

    sense_id: int = Field(foreign_key="sense.id", index=True)
    sense: "Sense" = Relationship(back_populates="glosses")
