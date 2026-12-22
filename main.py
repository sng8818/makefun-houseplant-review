import os
line = 'Performance review: waters me like a rumor, talks to me like a therapist, and still expects growth. Rating: needs sunlight.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line.strip())
print(line.strip())
