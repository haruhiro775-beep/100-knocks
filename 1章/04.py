s = "Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can."

words = s.split()

one = [1, 5, 6, 7, 8, 9, 15, 16, 19]

ans = {}#辞書型

for i in range(len(words)):
    if i + 1 in one:
        ans[words[i][0]] = i + 1
    else:
        ans[words[i][:2]] = i + 1

print(ans)