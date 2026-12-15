import gzip
import json
import math
import re
from pathlib import Path
from collections import Counter

import pandas as pd
from janome.tokenizer import Tokenizer

target = Path(__file__).resolve().parent / "jawiki-country.json.gz"


# マークアップ除去
def text_cleaner(text):

    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"<ref.*?>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<ref.*?/>", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"\{\{.*?\}\}", "", text)
    text = re.sub(r"\[\[.*?\|(.*?)\]\]", r"\1", text)
    text = re.sub(r"\[\[(.*?)\]\]", r"\1", text)
    text = text.replace("'''", "")
    text = text.replace("''", "")

    return text


t = Tokenizer()

doc_count = 0
df_counter = Counter()
japan_nouns = Counter()

# Wikipediaの全記事を読み込む
with gzip.open(target, "rt", encoding="utf-8") as f:

    for line in f:

        article = json.loads(line)

        cleaned = text_cleaner(article["text"])

        nouns = []

        # 名詞を抽出
        for token in t.tokenize(cleaned):

            pos = token.part_of_speech.split(",")[0]

            if pos == "名詞":
                nouns.append(token.base_form)

        # 全記事数を数える
        doc_count += 1

        # 名詞が何記事に登場したかを数える
        df_counter.update(set(nouns))

        # 日本の記事の名詞を集計
        if article["title"] == "日本":
            japan_nouns.update(nouns)


# 日本の記事の名詞の総数
total_japan_nouns = sum(japan_nouns.values())

if total_japan_nouns == 0:
    raise ValueError("日本の記事が見つからないか、名詞を抽出できませんでした。")


# TF・IDF・TF-IDFを計算
scores = []

for word, count in japan_nouns.items():

    # TF
    tf = count / total_japan_nouns

    # IDF
    idf = math.log(doc_count / df_counter[word]) + 1

    # TF-IDF
    tfidf = tf * idf

    scores.append((word, tf, idf, tfidf))


# TF-IDFの高い順に並べる
scores.sort(key=lambda x: x[3], reverse=True)

# 上位20語を取得
top20 = scores[:20]


# 表形式で表示
pd.set_option("display.unicode.east_asian_width", True)

df = pd.DataFrame(
    top20,
    columns=["名詞", "TF", "IDF", "TF-IDF"]
)

df.index += 1

print(df)