
import gzip
import json
import re

# Wikipediaの記事を読み込む
with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            text = data["text"]
            break

# カテゴリを含む行を抽出する
for line in text.split("\n"):
    if re.search(r"\[\[Category:", line):
        print(line)
