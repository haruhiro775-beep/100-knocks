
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

# セクション名とレベルを抽出する
sections = re.findall(r"^(={2,})\s*(.*?)\s*\1$", text, re.MULTILINE)

# 結果を表示する
for section in sections:
    level = len(section[0]) - 1
    name = section[1]

    print(name, level)
