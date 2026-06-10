# Ввод двух чисел
a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

# Выбор операции
operation = input("Введите операцию (+, -, *, /): ")

# Выполнение вычисления
if operation == "+":
    result = a + b
elif operation == "-":
    result = a - b
elif operation == "*":
    result = a * b
elif operation == "/":
    if b != 0:
        result = a / b
    else:
        result = "Ошибка: деление на ноль"
else:
    result = "Неизвестная операция"

print("Результат:", result)