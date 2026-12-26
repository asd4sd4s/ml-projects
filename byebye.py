print("Напишите 2 числа")
a = int(input())
b = int(input())
if a < 0 or b < 0:
    print("Неверные числа")
else:
    print("Выполняемая операция?")
    c = input()
    if c == "*":
        print(a, "*", b, "=", a * b)
    elif c == "+":
        print(a, "+", b, "=", a + b)
    elif c == "-":
        print(a, "-", b, "=", a - b)
    elif c == "/":
        if b != 0:
            print(a, "/", b, "=", a / b)
        else:
            print("На ноль делить нельзя!")
    else:
        print("Неверная операция")