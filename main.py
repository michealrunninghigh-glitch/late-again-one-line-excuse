import os
first = "Sorry, I arrived twenty minutes early, sat in my car "
second = "to avoid being awkwardly early, and fell asleep."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(first + second + "\n")
