"""Your Mom's Most Repeated Line entry for make.fun: one line, in her voice."""
import os

ENTRY = (
    "Udah makan belum? Nasinya di magicom, lauknya jangan dihabisin, "
    "itu buat bapakmu pulang kerja."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
