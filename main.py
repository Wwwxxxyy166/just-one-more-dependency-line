import os

# One tiny helper, 847 relatives: dependency math every agent knows.
ENTRY = """It's a tiny 3KB helper that pads strings — please ignore the 847 transitive packages it just adopted; they came as a family."""
LIMIT = 200

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
