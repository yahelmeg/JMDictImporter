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
