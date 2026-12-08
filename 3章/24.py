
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

# ファイル名を抽出する
files = re.findall(r"\[\[(?:ファイル|File):([^|\]]+)", text)

# 結果を表示する
for file in files:
    print(file)
