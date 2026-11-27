"""Monday review entry: writes one funny line to /output/entry.txt."""

import os

LINE = "My Monday: the alarm quit, the inbox had 47 unread, and my coffee asked to be transferred to Tuesday. One star, would not survive again."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
