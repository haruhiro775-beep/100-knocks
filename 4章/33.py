import spacy

# GiNZAを読み込む
nlp = spacy.load("ja_ginza")

text = "メロスは激怒した。必ず、かの邪智暴虐の王を除かなければならぬと決意した。メロスには政治がわからぬ。メロスは、村の牧人である。笛を吹き、羊と遊んで暮して来た。けれども邪悪に対しては、人一倍に敏感であった。"

doc = nlp(text)

print("係り元\t係り先")

# 係り受け関係を表示
for token in doc:

    if token.head != token:

        print(token.text + "\t" + token.head.text)