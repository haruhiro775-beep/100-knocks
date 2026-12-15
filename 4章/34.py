import spacy

nlp = spacy.load("ja_ginza")

text = "メロスは激怒した。必ず、かの邪智暴虐の王を除かなければならぬと決意した。メロスには政治がわからぬ。メロスは、村の牧人である。笛を吹き、羊と遊んで暮して来た。けれども邪悪に対しては、人一倍に敏感であった。"

doc = nlp(text)

for sent in doc.sents:

    for token in sent:

        # メロスが主語になっている場合
        if token.text == "メロス" and token.dep_ == "nsubj":

            # 文の中心となる述語を取得
            root = sent.root

            # 述語に助動詞などが係っている場合も取得
            predicate_tokens = [root]

            for child in root.children:

                if child.dep_ in ["aux", "cop"]:
                    predicate_tokens.append(child)

            # 元の文章の順番に並べる
            predicate_tokens.sort(key=lambda x: x.i)

            predicate = "".join(t.text for t in predicate_tokens)

            print("主語：" + token.text)
            print("述語：" + predicate)
            print()