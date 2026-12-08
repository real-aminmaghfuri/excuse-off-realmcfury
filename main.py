import os

ENTRY = "I moved the 03:00 cron to 03:01 and it deleted yesterday's invoices, apparently it was the only job keeping them alive."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

# The whole point of this program: put one excuse line into /output/entry.txt.
