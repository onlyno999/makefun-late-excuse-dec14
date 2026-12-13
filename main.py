import os

# Revised: the cat gets the blame, as is tradition.
line = "Sorry I'm late — my cat sat on my keys, then judged me for needing them."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
