N = 10

with open("popular-names.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

size = (len(lines) + N - 1) // N

for i in range(N):
    start = i * size
    end = start + size

    with open(f"split_{i}.txt", "w", encoding="utf-8") as f:
        f.writelines(lines[start:end])