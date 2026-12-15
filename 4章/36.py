import gzip
import json
import re
from pathlib import Path
from collections import Counter
from janome.tokenizer import Tokenizer

# データファイルの場所
target = Path(__file__).resolve().parent / "jawiki-country.json.gz"


# wiki特有のマークアップ除去
def text_cleaner(text):

    # HTMLコメントを削除
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)

    # refタグを削除
    text = re.sub(r"<ref.*?>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<ref.*?/>", "", text)

    # HTMLタグを削除
    text = re.sub(r"<.*?>", "", text)

    # Wikipediaのテンプレートを削除
    text = re.sub(r"\{\{.*?\}\}", "", text)

    # リンクの表示部分だけ残す
    text = re.sub(r"\[\[.*?\|(.*?)\]\]", r"\1", text)
    text = re.sub(r"\[\[(.*?)\]\]", r"\1", text)

    # 強調表現を削除
    text = text.replace("'''", "")
    text = text.replace("''", "")

    return text


t = Tokenizer()
counter = Counter()

# Wikipediaの記事を読み込む
with gzip.open(target, "rt", encoding="utf-8") as f:

    for line in f:

        article = json.loads(line)

        # マークアップを除去（上のやつ）
        cleaned = text_cleaner(article["text"])

        # 形態素解析
        for token in t.tokenize(cleaned):

            pos = token.part_of_speech.split(",")[0]

            # 記号以外を集計
            if pos != "記号":
                counter[token.base_form] += 1


# 出現頻度上位20語を表示
for word, count in counter.most_common(20):

    print(word, count)