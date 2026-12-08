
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

# カテゴリ名を抽出する
categories = re.findall(r"\[\[Category:(.*?)\]\]", text)

# 抽出したカテゴリ名を表示する
for category in categories:
    print(category)
