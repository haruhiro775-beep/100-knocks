import gzip
import json
import re
from pathlib import Path
from collections import Counter

import matplotlib.pyplot as plt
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
counter = Counter()

# Wikipediaの記事を読み込む
with gzip.open(target, "rt", encoding="utf-8") as f:

    for line in f:

        article = json.loads(line)

        cleaned = text_cleaner(article["text"])

        for token in t.tokenize(cleaned):

            pos = token.part_of_speech.split(",")[0]

            # 記号以外を集計
            if pos != "記号":
                counter[token.base_form] += 1


# 出現頻度の高い順に並べる
frequencies = sorted(counter.values(), reverse=True)

# 単語の順位を作成
ranks = range(1, len(frequencies) + 1)


# グラフを表示
plt.figure(figsize=(8, 6))

plt.scatter(ranks, frequencies)

# 両対数表示
plt.xscale("log")
plt.yscale("log")

plt.xlabel("出現頻度の順位")
plt.ylabel("出現頻度")
plt.title("Zipfの法則")

plt.grid(True)
plt.show()