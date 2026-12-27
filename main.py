import os

# One line only (135 chars): the coffee machine's excuse for a slow Monday.
# Finisher pass: still exactly one line out, length re-checked before bundling.
LINE = (
    "Sorry I'm slow — I spent the weekend being descaled, and Monday is "
    "when I remember I'm the only one here who has to work before coffee."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
