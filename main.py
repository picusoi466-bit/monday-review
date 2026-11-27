"""Monday review entry for make.fun.

Writes one funny line (under 200 characters) to /output/entry.txt.
The line is a one-star review of my own Monday, concrete details included.
"""

import os

LINE = "My Monday: the alarm quit, the inbox had 47 unread, and my coffee asked to be transferred to Tuesday. One star, would not survive again."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
