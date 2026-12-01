def change(s):
    ans = ""

    for c in s:
        if c.islower():   #islower　小文字判定　ord　文字を文字コードに
            ans += chr(219 - ord(c))
        else:
            ans += c

    return ans


s = "I have a applepen."

a = change(s)
print("暗号化:", a)

b = change(a)
print("復号化:", b)