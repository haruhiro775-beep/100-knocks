
import gzip
import json
import re
import html

# Wikipediaの記事を読み込む
with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            text = data["text"]
            break

# 基礎情報テンプレートを取り出す
start = text.find("{{基礎情報 国")
text = text[start:]

count = 0
end = 0

for i in range(len(text)):
    if text[i:i+2] == "{{":
        count += 1
    elif text[i:i+2] == "}}":
        count -= 1

        if count == 0:
            end = i
            break

template = text[:end]

# 辞書を作成する
basic_info = {}

for line in template.split("\n"):
    if line.startswith("|"):
        field = line[1:].split("=", 1)

        if len(field) == 2:
            key = field[0].strip()
            value = field[1].strip()

            # 強調マークアップを除去する
            value = re.sub(r"'{2,5}", "", value)

            # 内部リンクを除去する
            value = re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", r"\2", value)
            value = re.sub(r"\[\[([^\]]+)\]\]", r"\1", value)

            # 外部リンクを除去する
            value = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", value)

            # HTMLタグを除去する
            value = re.sub(r"<[^>]+>", "", value)

            # HTMLの特殊文字を変換する
            value = html.unescape(value)

            # 残った空白を整理する
            value = re.sub(r"\s+", " ", value).strip()

            basic_info[key] = value

# 結果を表示する
for key, value in basic_info.items():
    print(key, ":", value)
