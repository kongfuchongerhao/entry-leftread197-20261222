# One-sentence excuse for leaving someone on read (make.fun entry).
# Escalation joke: weak reply, unhinged paragraph, press release.
import os

LINE = (
    "I left you on read because 'haha yeah' felt too weak, a full "
    "paragraph felt unhinged, and by day three my reply needed a "
    "press release."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
