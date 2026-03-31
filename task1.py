a, b = map(int, input().split())
if not (a+b)%2:
# сума чисел однакової парності завжди парне число (остача 0)
    print("Yes")
else:
    print("No")