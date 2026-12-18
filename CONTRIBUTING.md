# Contributing

## Adding test cases

Add rows to `cases.csv`: `id, message, item, quantity, address`.

- `id`: short and unique, e.g. `rice-02`.
- `message`: a realistic customer message in Somali. Write it yourself or get permission; no real names, phone numbers or exact private addresses.
- `item`, `quantity`, `address`: copy the words exactly as they appear in the message. Leave a field empty if the message doesn't contain it.
- Mix it up: different dialects and spellings, missing fields, several items, typos, mixed Somali/English.

Run `python run.py` before opening a pull request. It checks the scoring logic and that `cases.csv` is well formed.

## Code changes

- Standard library only. No new dependencies.
- Keep `run.py` a single file.
- If you change scoring, add an `assert` to `self_check()` that shows the new behaviour.

## Pull requests

One topic per pull request. CI must pass before merge.
