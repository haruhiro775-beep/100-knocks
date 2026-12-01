s = "Now I need a drink, alcoholic of course, after the heavy lectures involving quantum mechanics."

words = s.split()#英文をスペースで区切る

ans = []

for word in words:
    word = word.replace(",", "")
    word = word.replace(".", "")
    ans.append(len(word))#append リストの最後に要素を追加する

print(ans)