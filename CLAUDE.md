# Project rules

- Single file: all logic lives in `run.py`. Standard library only, no dependencies.
- `python run.py` (no args) is the test. Run it after any change; add an `assert` to `self_check()` for new scoring behaviour.
- `cases.csv` columns are fixed: `id, message, item, quantity, address`. Expected fields are copied verbatim from the message; empty if absent.
- Never commit API keys. Keys come from `OPENROUTER_API_KEY` / `GEMINI_API_KEY` env vars or `.env` (gitignored).
- Don't write or "fix" Somali test messages without the user's review: they must be checked by a native speaker.
- `reply_ok` in `results.csv` is filled by a human only. Never auto-fill it.
