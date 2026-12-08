
import gzip
import json

# gzipファイルを開く
with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:

    # 1行ずつ読み込む
    for line in f:
        # JSON形式を辞書型に変換する
        data = json.loads(line)

        # 記事名がイギリスの場合
        if data["title"] == "イギリス":
            # 記事本文を表示する
            print(data["text"])
            break
