# Somali Order Benchmark

How well do AI models understand shop orders written in Somali, and can they reply in natural Somali?

Each test case is a customer message with the correct item, quantity and address. A script checks the extracted fields. A native speaker marks each Somali reply pass or fail by hand.

## Run

```sh
python run.py                      # scoring self-check
export OPENROUTER_API_KEY=...      # and/or GEMINI_API_KEY=...
python run.py some/openrouter-model gemini:some-gemini-model
```

Results go to `results.csv`. Fill the `reply_ok` column with 1 or 0.

## Data

`cases.csv`: `id, message, item, quantity, address`. Leave a field empty if the message doesn't contain it.

## License

Code: MIT. Dataset (`cases.csv`): CC BY 4.0.
