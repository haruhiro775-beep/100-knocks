
# 36. 単語の出現頻度

import gzip
import html
import json
import re
from pathlib import Path
from collections import Counter
from janome.tokenizer import Tokenizer

# 入力ファイルの場所
filename = Path(__file__).resolve().parent / "jawiki-country.json.gz"


# Wikipediaのマークアップを取り除く関数
def text_cleaner(text):

    # HTMLコメントを削除
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)

    # 脚注を削除
    text = re.sub(r"<ref\b[^>]*?/>", "", text)
    text = re.sub(r"<ref\b[^>]*>.*?</ref\s*>", "", text, flags=re.DOTALL)

    # HTMLタグを削除
    text = re.sub(r"<[^>]+>", "", text)

    # 表を削除
    text = re.sub(r"\{\|.*?\|\}", "", text, flags=re.DOTALL)

    # 入れ子になったテンプレートを内側から削除
    while re.search(r"\{\{[^{}]*\}\}", text):
        text = re.sub(r"\{\{[^{}]*\}\}", "", text)

    # ファイルやカテゴリの行を削除
    text = re.sub(
        r"^\[\[(?:File|ファイル|Category|カテゴリ):.*$",
        "",
        text,
        flags=re.MULTILINE | re.IGNORECASE
    )

    # 内部リンクは表示される文字だけ残す
    text = re.sub(
        r"\[\[(?:[^|\]]*\|)*([^|\]]*)\]\]",
        r"\1",
        text
    )

    # 外部リンクは表示名だけ残す
    text = re.sub(
        r"\[https?://[^\s\]]+\s*([^\]]*)\]",
        r"\1",
        text
    )

    # 残ったURLを削除
    text = re.sub(r"https?://\S+", "", text)

    # 強調表現を削除
    text = re.sub(r"'{2,5}", "", text)

    # 見出しの記号を削除
    text = re.sub(
        r"^=+\s*(.*?)\s*=+\s*$",
        r"\1",
        text,
        flags=re.MULTILINE
    )

    # 箇条書きの記号を削除
    text = re.sub(r"^[*#:;]+", "", text, flags=re.MULTILINE)

    # HTMLの特殊文字を通常の文字に変換
    text = html.unescape(text)

    return text


# Janomeの準備
t = Tokenizer()

# 単語の出現回数を記録する
counter = Counter()


# Wikipediaの記事を1つずつ読み込む
with gzip.open(filename, "rt", encoding="utf-8") as f:

    for line in f:

        article = json.loads(line)

        # マークアップを取り除く
        text = text_cleaner(article["text"])

        # 文章を1行ずつ形態素解析する
        for line in text.split("\n"):

            if line.strip() == "":
                continue

            for token in t.tokenize(line):

                # 品詞を取得する
                pos = token.part_of_speech.split(",")[0]

                # 記号と空白を除いて出現回数を数える
                if pos != "記号" and not token.surface.isspace():
                    counter[token.base_form] += 1


# 出現頻度の高い20語を表示
print("出現頻度の高い20語:")

for word, count in counter.most_common(20):
    print(word, count)
