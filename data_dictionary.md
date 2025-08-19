# Data Dictionary: quotes.csv

| Column | Type   | Description                                | Example                                    |
|------- |--------|--------------------------------------------|--------------------------------------------|
| text   | string | Quote text                                  | "The world as we have created it..."       |
| author | string | Author's name                               | Albert Einstein                            |
| tags   | string | Comma-separated list of tags for the quote  | change,deep-thoughts,thinking,world        |

Notes:
- `tags` are stored as a single comma-separated string. Split on comma if you need a list.
- Dataset is de-duplicated on (`text`, `author`).
