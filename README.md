# JMdict Importer

A general-purpose project for importing Japanese dictionary data from JMdict into PostgreSQL / SQLite.

The project serves as a reusable foundation for other applications that require Japanese dictionary data, providing a structured relational database that can be extended to fit different use cases.

## Database Models

The database is organized around the following models:

- **Entry** – Represents a dictionary entry.
- **Kanji** – Stores the written forms associated with an entry.
- **Kana** – Stores the reading forms associated with an entry.
- **Sense** – Represents an individual meaning of an entry.
- **Gloss** – Stores translations for each sense.
- **Tag** – Stores JMdict tag definitions, such as parts of speech, fields, dialects, and miscellaneous classifications.

### Relationships

- **Entry** can have multiple Kanji forms, Kana forms, and Senses.
- **Sense** can have multiple Glosses.
- **Sense** can be associated with multiple Kanji and Kana forms.
- **Sense** can have multiple Tags in each classification category.
- **Kanji** and **Kana** forms can also be associated with multiple Tags.

Many-to-many relationships are implemented using dedicated association tables. SQLModel's `Relationship` and `back_populates` allow navigation from both sides of these relationships.

## Data Source

Dictionary data is sourced from [JMdict](https://www.edrdg.org/jmdict/j_jmdict.html), using the JSON distribution provided by [jmdict-simplified](https://github.com/scriptin/jmdict-simplified).

## Schema

### Core tables

| Table | Columns | Notes |
|---|---|---|
| `entry` | `id` (PK), `entry_id` (unique, indexed) | `id` is the primary key that other tables reference |
| `kanji` | `id` (PK), `text` (indexed), `common`, `entry_id` (FK → `entry.id`, indexed) | Written forms |
| `kana` | `id` (PK), `text` (indexed), `common`, `entry_id` (FK → `entry.id`, indexed) | Reading forms |
| `sense` | `id` (PK), `entry_id` (FK → `entry.id`, indexed) | One meaning of an entry |
| `gloss` | `id` (PK), `lang`, `gender`, `type`, `text`, `sense_id` (FK → `sense.id`, indexed) | Translation text for a sense |
| `tag` | `id` (PK), `name` (unique, indexed), `definition` | JMdict tags such as `n`, `v5m`, `uk` |

### Association tables

All have a composite primary key made of both columns.

| Table | Columns | Connects |
|---|---|---|
| `kanjisenselink` | `kanji_id`, `sense_id` | senses restricted to specific kanji forms |
| `kanasenselink` | `kana_id`, `sense_id` | senses restricted to specific readings |
| `kanjikanalink` | `kanji_id`, `kana_id` | which readings apply to which kanji forms |
| `kanjitaglink` | `kanji_id`, `tag_id` | tags on kanji forms |
| `kanataglink` | `kana_id`, `tag_id` | tags on readings |
| `sensepartofspeechlink` | `sense_id`, `tag_id` | part-of-speech tags |
| `sensefieldlink` | `sense_id`, `tag_id` | field tags (e.g. medicine, computing) |
| `sensedialectlink` | `sense_id`, `tag_id` | dialect tags |
| `sensemisclink` | `sense_id`, `tag_id` | miscellaneous tags (e.g. usually written in kana) |

### Diagram

```mermaid
erDiagram
    ENTRY ||--o{ KANJI : has
    ENTRY ||--o{ KANA : has
    ENTRY ||--o{ SENSE : has
    SENSE ||--o{ GLOSS : has
    SENSE }o--o{ KANJI : restricted_to
    SENSE }o--o{ KANA : restricted_to
    KANJI }o--o{ KANA : read_as
    SENSE }o--o{ TAG : "pos / field / dialect / misc"
    KANJI }o--o{ TAG : tagged
    KANA }o--o{ TAG : tagged
```
