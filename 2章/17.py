with open("popular-names.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

names = set()

for line in lines:
    names.add(line.split("\t")[0])

for name in sorted(names):
    print(name)