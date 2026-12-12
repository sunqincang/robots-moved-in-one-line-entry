import os

# One fixed robots-moved-in joke, written byte-for-byte: the robot vacuum
# leaving passive-aggressive notes in the dust it refused to pick up.
line = "My robot vacuum has started leaving passive-aggressive notes \u2014 yesterday it wrote \u201ccleaned around your shoes again, you\u2019re welcome\u201d in the dust it refused to pick up."

# No trailing newline: the gate counts the file's characters (1 to 240),
# so the program writes exactly the line, nothing more. The line is 166
# characters: the vacuum's note is the surprise turn, and the dust it
# refused to pick up is the everyday detail that makes it land.

# The harness runs the entry with /output as its output directory; honor
# MAKEFUN_OUTPUT_DIR when the runner sets one, otherwise use /output.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
