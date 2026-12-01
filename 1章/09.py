import random

s = "I couldn't believe that I could actually understand what I was reading : the phenomenal power of the human mind ."

words = s.split()
ans = []

for word in words:
    if len(word) > 4:
        first = word[0]
        last = word[-1]
        middle = list(word[1:-1])

        random.shuffle(middle)#shuffle　シャッフルする関数

        word = first + "".join(middle) + last

    ans.append(word)

print(" ".join(ans))