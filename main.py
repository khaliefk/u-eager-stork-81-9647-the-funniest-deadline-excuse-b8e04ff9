import os

ENTRY = "I finished it at 2am, then my cat sat on the laptop, hit send, and emailed my boss a blank page called final_final_v2."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
