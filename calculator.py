print("простой калькулятор")

n1 = float(input("введите число:\n").replace(",", "."))
oper = input("+,-,*,/:\n")
n2 = float(input("введите число:\n").replace(",", "."))

if oper == "+":
    result = n1 + n2
    print("Результат:", result)
elif oper == "-":
    result = n1 - n2
    print("Результат:", result)
elif oper == "*":
    result = n1 * n2
    print("Результат:", result)
elif oper == "/":
    if n2 != 0:
        result = n1 / n2
        print("Результат:", result)
    else:
        print("на ноль делить нельзя")
else:
    print("неизвестная операция")