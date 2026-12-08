
import gzip
import json
import re
import requests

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

            basic_info[key] = value

# 国旗画像のファイル名を取得する
flag = basic_info["国旗画像"]

# MediaWiki APIのURL
url = "https://ja.wikipedia.org/w/api.php"

# APIに渡すパラメータ
params = {
    "action": "query",
    "format": "json",
    "prop": "imageinfo",
    "iiprop": "url",
    "titles": "File:" + flag
}

# APIにアクセスする
response = requests.get(url, params=params)
result = response.json()

# 画像のURLを取得する
pages = result["query"]["pages"]

for page in pages.values():
    image_url = page["imageinfo"][0]["url"]
    print(image_url)
