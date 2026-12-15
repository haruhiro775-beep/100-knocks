import gzip
import json
import re
from pathlib import Path
from collections import Counter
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

            # 名詞だけを集計
            if pos == "名詞":
                counter[token.base_form] += 1


# 名詞の出現頻度上位20語を表示
for word, count in counter.most_common(20):

    print(word, count)