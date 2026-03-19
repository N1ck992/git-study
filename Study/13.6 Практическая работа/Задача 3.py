# Задача 3. Число наоборот
# Что нужно сделать
# Пользователь вводит два числа: N и K.

# Напишите программу, которая переворачивает каждое из введённых чисел, то есть записывает эти числа в обратном порядке.

# Пример

# Введите первое число: 102
# Введите второе число: 123

# Первое число наоборот: 201
# Второе число наоборот: 321

def reverse_number(num):
    reversed_num = 0
    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10
    return reversed_num


# Основная программа
Fnum = int(input("Введите первое число: "))
Snum = int(input("Введите второе число: "))

n_reversed = reverse_number(Fnum)
k_reversed = reverse_number(Snum)

print("Первое число наоборот:", n_reversed)
print("Второе число наоборот:", k_reversed)
