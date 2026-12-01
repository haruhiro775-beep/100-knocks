def make_sentence(x, y, z):
    ans = str(x) + "時の" + y + "は" + str(z)#str数字を文字列に
    return ans

print(make_sentence(12, "気温", 22.4))