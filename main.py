import os

# Save the Burnt Rice: A Three-Step Kitchen Rescue.
# Mechanism: stop the steam carrying smoke upward (clean bowl, no
# scraping), let white bread drink the burnt smell, then fluff with
# a fork so the saved grains stay separate, not mushy.
LINE = (
    "1. Off the heat now: spoon only the pale top rice into a clean "
    "bowl, never scraping the scorched bottom. "
    "2. Lay a slice of white bread on top and cover 5 minutes; it drinks "
    "the burnt smell. "
    "3. Discard the bread, fluff with a fork, and serve."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
