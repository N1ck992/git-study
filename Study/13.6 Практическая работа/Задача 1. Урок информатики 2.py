def to_scientific(x):
    if x <= 0:
        return None

    a = x
    n = 0

    while a >= 10:
        a /= 10
        n += 1

    while a < 1:
        a *= 10
        n -= 1
        
    return a, n

x = float(input("Введите число: "))

result = to_scientific(x)

if result is None:
    print("Ошибка: число должно быть больше нуля.")
else:
    a, n = result
    print(f"Формат плавающей точки: x = {a} * 10 ** {n}")