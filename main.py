# Your Mom's Most Repeated Line
import os

LINE = "Udah makan belum? Nasinya di magicom, lauknya jangan dihabisin, itu buat bapakmu pulang kerja."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)  # one line
