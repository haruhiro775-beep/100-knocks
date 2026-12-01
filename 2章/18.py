from collections import Counter

with open("popular-names.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

names = []

for line in lines:
    names.append(line.split("\t")[0])

counts = Counter(names)

for name, count in counts.most_common():
    print(count, name)