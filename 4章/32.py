from janome.tokenizer import Tokenizer

text = "メロスは激怒した。必ず、かの邪智暴虐の王を除かなければならぬと決意した。メロスには政治がわからぬ。メロスは、村の牧人である。笛を吹き、羊と遊んで暮して来た。けれども邪悪に対しては、人一倍に敏感であった。"

t = Tokenizer()

tokens = list(t.tokenize(text))

# 「名詞」「の」「名詞」の組み合わせを探す
for i in range(len(tokens) - 2):

    pos1 = tokens[i].part_of_speech.split(",")[0]
    pos2 = tokens[i + 1].part_of_speech.split(",")[0]
    pos3 = tokens[i + 2].part_of_speech.split(",")[0]

    if pos1 == "名詞" and tokens[i + 1].surface == "の" and pos3 == "名詞":

        print(tokens[i].surface + "の" + tokens[i + 2].surface)