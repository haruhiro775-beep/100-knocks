a = "paraparaparadise"
b = "paragraph"

X = set()
Y = set()

for i in range(len(a) - 1):
    X.add(a[i:i+2])        #Xのbi-gram

for i in range(len(b) - 1):
    Y.add(b[i:i+2])        #Yのbi-gram

print("X:", X)
print("Y:", Y)

print("和集合:", X | Y)
print("積集合:", X & Y)
print("差集合:", X - Y)

print("seはXに含まれるか:", "se" in X)
print("seはYに含まれるか:", "se" in Y)