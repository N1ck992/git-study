def numeral_count(number):
    if number < 0:
        print("Число отрицательное! Обнуляю.")
        return 0

    count = 0
    while number > 0:
        number //= 10
        count += 1
    
    return count


firstTask = int(input("Введите первое число: "))
secondTask = int(input("Введите второе число: "))

firstNumeral = numeral_count(firstTask)
secondNumeral = numeral_count(secondTask)

if firstNumeral > secondNumeral:
    print("Цифр болььшее в первом число.")
elif firstNumeral < secondNumeral:
    print("Цифр боьше во втором числе.")
else:
    print("Равное кол-во цифр!")
    
# =	Простое присваивание	x = y	x = 5
# +=	Прибавляет к переменной	x = x + y	x = 3; x += 2 # x = 5
# -=	Вычитает из переменной	x = x - y	x = 5; x -= 2 # x = 3
# *=	Умножает переменную	x = x * y	x = 4; x *= 3 # x = 12
# /=	Делит переменную (результат float)	x = x / y	x = 10; x /= 4 # x = 2.5
# //=	Делит переменную нацело (целая часть)	x = x // y	x = 10; x //= 3 # x = 3
# %=	Берёт остаток от деления	x = x % y	x = 10; x %= 3 # x = 1
# **=	Возводит в степень	x = x ** y	x = 2; x **= 3 # x = 8
# &=	Побитовое И	x = x & y	x = 5; x &= 3 # x = 1
# `	=`	Побитовое ИЛИ	`x = x
# ^=	Побитовое исключающее ИЛИ (XOR)	x = x ^ y	x = 5; x ^= 3 # x = 6
# <<=	Сдвиг влево на n бит	x = x << y	x = 3; x <<= 2 # x = 12
# >>=	Сдвиг вправо на n бит	x = x >> y	x = 12; x >>= 2 # x = 3