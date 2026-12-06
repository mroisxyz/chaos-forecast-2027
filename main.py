import os

LINE = "2027: a carton of eggs hits $23, and my bank starts accepting them as collateral."
assert 1 <= len(LINE) <= 140, "the gate allows 1 to 140 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
