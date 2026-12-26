# Bengali and English synthetic fixture

This folder contains five short records in `records.jsonl` for checking how evaluation code handles Bengali and English in the same utterance.

## Source and safety

Every sentence was written for this fixture. The people, plans and details are fictional. There is no audio, no copied source text, no contact detail and no account or payment detail in any row. Each row carries `source` set to `synthetic` so downstream tooling can keep this material apart from collected speech.

## Script choices

Bengali words use Bengali script. English words that a speaker would insert into the sentence stay in Latin script, as in `library`, `report` and `online order`. This mirrors a common written form of mixed speech and gives script aware checks something concrete to measure.

## Row fields

Each row includes the fields accepted by the record validator in this repository, plus three fixture fields:

1. `romanized` gives the whole sentence in Latin letters using common informal spelling. It is a reading aid rather than a formal transliteration scheme, so spelling follows everyday usage instead of a strict character mapping.
2. `english_gloss` gives a plain English rendering of the meaning.
3. `source` records that the row is synthetic.

The `language` value is `bn+en` on every row. The `hypothesis` matches the `reference` so the fixture can also serve as a simple exact match example.
