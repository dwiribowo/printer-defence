import os

TEXT = "I didn't jam \u2014 I swallowed page 47 before it could embarrass us both in that meeting. You're welcome."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
