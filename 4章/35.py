import spacy

nlp = spacy.load("ja_ginza")

text = "メロスは激怒した。"

doc = nlp(text)

# 品詞の日本語表記
pos_dict = {
    "NOUN": "名詞",
    "PROPN": "固有名詞",
    "VERB": "動詞",
    "ADJ": "形容詞",
    "ADV": "副詞",
    "ADP": "助詞",
    "AUX": "助動詞",
    "PRON": "代名詞",
    "PART": "助詞",
    "PUNCT": "句読点"
}

# 係り受け関係の日本語表記
dep_dict = {
    "nsubj": "主語",
    "obj": "目的語",
    "iobj": "間接目的語",
    "ROOT": "述語",
    "root": "述語",
    "aux": "助動詞",
    "case": "格助詞",
    "punct": "句読点",
    "advmod": "副詞的修飾",
    "obl": "補語・修飾語",
    "compound": "複合語"
}

# 係り受け木を表示する関数
def print_tree(token, level=0):

    pos = pos_dict.get(token.pos_, token.pos_)
    dep = dep_dict.get(token.dep_, token.dep_)

    print("  " * level + token.text + "（" + pos + "・" + dep + "）")

    # 子のトークンを順番に表示
    for child in sorted(token.children, key=lambda x: x.i):

        print_tree(child, level + 1)


# ルートから木を表示
for sent in doc.sents:

    print_tree(sent.root)