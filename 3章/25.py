
import gzip
import json

# Wikipediaの記事を読み込む
with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        if data["title"] == "イギリス":
            text = data["text"]
            break

# 基礎情報テンプレートの開始位置を探す
start = text.find("{{基礎情報 国")

# テンプレートの開始位置から処理する
text = text[start:]

# {{ と }} の数を数える
count = 0
end = 0

for i in range(len(text)):
    if text[i:i+2] == "{{":
        count += 1
    elif text[i:i+2] == "}}":
        count -= 1

        # 最初のテンプレートが終了した場合
        if count == 0:
            end = i
            break

# 基礎情報テンプレートを取り出す
template = text[:end]

# フィールド名と値を辞書に格納する
basic_info = {}

for line in template.split("\n"):
    if line.startswith("|"):
        # 最初の = でフィールド名と値を分割する
        field = line[1:].split("=", 1)

        if len(field) == 2:
            key = field[0].strip()
            value = field[1].strip()

            basic_info[key] = value

# 辞書の内容を表示する
for key, value in basic_info.items():
    print(key, ":", value)
