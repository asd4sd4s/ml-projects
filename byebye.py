a1 = int(input())
b1 = int(input())
a2 = int(input())
b2 = int(input())
if a1 > a2:
    n1 = a1
else:
    n1 = a2
if b1 < b2:
    k1 = b1
else:
    k1 = b2
if n1 == k1:
    print(n1)
elif n1 < k1:
    print(n1, k1)
else:
    print("пустое множество")