# Bengali and English synthetic fixture

This folder contains five short records in `records.jsonl` for checking how evaluation code handles Bengali and English in the same utterance.

## Source and safety

Every sentence was written for this fixture. The people, plans and details are fictional. There is no audio, no copied source text, no contact detail and no account or payment detail in any row. The metadata on each row carries `source` set to `synthetic` so downstream tooling can keep this material apart from collected speech.

## Script choices

Bengali words use Bengali script. English words that a speaker would insert into the sentence stay in Latin script, as in `library`, `report` and `online order`. This mirrors a common written form of mixed speech and gives script aware checks something concrete to measure.

## Row fields

Each row follows the record schema in this repository. The `language` value is `bn` on every row because Bengali is the primary language, and English is recorded in the `metadata` object. The `hypothesis` matches the `reference` so the fixture can also serve as a simple exact match example.

The `metadata` object holds the fixture specific detail:

1. `source` records that the row is synthetic.
2. `code_switch_languages` lists `en` for the English words mixed into each sentence.
3. `romanized` gives the whole sentence in Latin letters using common informal spelling. It is a reading aid rather than a formal transliteration scheme, so spelling follows everyday usage instead of a strict character mapping.
4. `english_gloss` gives a plain English rendering of the meaning.
5. `linguistic_review` is `pending` on every row.

## Review status

Linguistic review is still pending. These rows have not had native speaker review yet, so the wording and the romanized spelling should be treated as provisional until that review happens.
