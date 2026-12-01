def n_gram(s, n):
    ans = []

    for i in range(len(s) - n + 1):
        ans.append(s[i:i+n])

    return ans


s = "I am an NLPer"

print(n_gram(s, 3))

words = s.split()
print(n_gram(words, 2))
