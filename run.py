"""Somali order benchmark.

Usage:
  python run.py                         # run scoring self-check
  python run.py MODEL [MODEL ...]       # run cases.csv against models

MODEL is an OpenRouter model id (e.g. from openrouter.ai/models),
or "gemini:<model>" to use the Google AI Studio free tier.
Keys: OPENROUTER_API_KEY, GEMINI_API_KEY.
"""
import csv
import json
import os
import sys
import urllib.request

ENDPOINTS = {
    "openrouter": ("https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY"),
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "GEMINI_API_KEY"),
}

PROMPT = """You take orders for a small shop. The customer writes in Somali.
Read the message and answer with JSON only, no other text:
{"item": "...", "quantity": "...", "address": "...", "reply": "..."}
- item, quantity, address: copied from the message, empty string if missing.
- reply: a short, polite reply to the customer in natural Somali.

Customer message:
"""


def call_model(model, message):
    provider, name = model.split(":", 1) if model.startswith("gemini:") else ("openrouter", model)
    url, key_var = ENDPOINTS[provider]
    body = json.dumps({"model": name, "messages": [{"role": "user", "content": PROMPT + message}]})
    req = urllib.request.Request(url, body.encode(), {
        "Authorization": f"Bearer {os.environ[key_var]}",
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def parse(text):
    # Models often wrap JSON in ```json fences or add a sentence; take the outermost {...}.
    try:
        return json.loads(text[text.index("{"):text.rindex("}") + 1])
    except ValueError:
        return {}


def norm(s):
    return " ".join(str(s).lower().split())


def match(expected, got):
    # ponytail: loose containment match; swap for per-field rules if it misjudges cases.
    e, g = norm(expected), norm(got)
    return e == g or (bool(e) and bool(g) and (e in g or g in e))


def run(models):
    with open("cases.csv", newline="", encoding="utf-8") as f:
        cases = list(csv.DictReader(f))
    fields = ["item", "quantity", "address"]
    rows = []
    for model in models:
        correct = 0
        for c in cases:
            try:
                raw = call_model(model, c["message"])
            except Exception as e:  # keep going; one bad call shouldn't kill the run
                raw = f"ERROR: {e}"
            got = parse(raw)
            row = {"id": c["id"], "model": model, "raw": raw, "reply": got.get("reply", ""), "reply_ok": ""}
            for k in fields:
                row[k] = got.get(k, "")
                row[k + "_ok"] = int(match(c[k], row[k]))
                correct += row[k + "_ok"]
            rows.append(row)
            print(model, c["id"], "done", flush=True)
        print(f"{model}: {correct}/{len(cases) * len(fields)} fields correct")
    cols = ["id", "model", *fields, *(k + "_ok" for k in fields), "reply", "reply_ok", "raw"]
    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)
    print("Wrote results.csv. Fill reply_ok (1/0) by hand.")


def self_check():
    assert parse('```json\n{"item": "bariis"}\n```') == {"item": "bariis"}
    assert parse("no json here") == {}
    assert match("2 kiilo", "2 Kiilo")
    assert match("Jigjiga xaafadda 05", "jigjiga xaafadda 05, near the mosque")
    assert match("", "")
    assert not match("bariis", "")
    assert not match("sonkor", "bariis")
    # cases.csv rules: fixed columns, unique non-empty ids, non-empty message.
    with open("cases.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == ["id", "message", "item", "quantity", "address"], reader.fieldnames
        cases = list(reader)
    ids = [c["id"] for c in cases]
    assert all(c["message"].strip() for c in cases), "every case needs a message"
    assert all(ids) and len(ids) == len(set(ids)), "ids must be non-empty and unique"
    print(f"self-check ok ({len(ids)} cases)")


if __name__ == "__main__":
    run(sys.argv[1:]) if len(sys.argv) > 1 else self_check()
