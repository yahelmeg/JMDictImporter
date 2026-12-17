from sqlmodel import SQLModel, Field


class KanjiTagLink(SQLModel, table=True):
    kanji_id: int = Field(foreign_key="kanji.id", primary_key=True)
    tag_id: int = Field(foreign_key="tag.id", primary_key=True)


class KanaTagLink(SQLModel, table=True):
    kana_id: int = Field(foreign_key="kana.id", primary_key=True)
    tag_id: int = Field(foreign_key="tag.id", primary_key=True)


class KanaSenseLink(SQLModel, table=True):
    kana_id: int = Field(foreign_key="kana.id", primary_key=True)
    sense_id: int = Field(foreign_key="sense.id", primary_key=True)


class KanjiSenseLink(SQLModel, table=True):
    kanji_id: int = Field(foreign_key="kanji.id", primary_key=True)
    sense_id: int = Field(foreign_key="sense.id", primary_key=True)


class KanjiKanaLink(SQLModel, table=True):
    kanji_id: int = Field(foreign_key="kanji.id", primary_key=True)
    kana_id: int = Field(foreign_key="kana.id", primary_key=True)

class SenseTagLinkBase(SQLModel):
    sense_id: int = Field(foreign_key="sense.id", primary_key=True)
    tag_id: int = Field(foreign_key="tag.id", primary_key=True)


class SensePartOfSpeechLink(SenseTagLinkBase, table=True):
    pass


class SenseFieldLink(SenseTagLinkBase, table=True):
    pass


class SenseDialectLink(SenseTagLinkBase, table=True):
    pass


class SenseMiscLink(SenseTagLinkBase, table=True):
    pass