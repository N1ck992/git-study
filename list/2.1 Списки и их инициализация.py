# number_list = [1, 5, 2, -7, 6]
# for _ in range(5): 
#     new_num = int(input("Введите число: "))
#     number_list.append(new_num) # append = добавить в конец (перевод)
# for number in number_list:
#     print(number, "** 2 =", number ** 2)



# for number in 1, 5, 2, -7, 6:
#     print(number, "** 2 =", number **2)
#############################################
# meters = int(input("Введите кол-во метров: "))
# for meters in 100, 90, 95, 87, 102:
#     if meters % 3 == 0:
#         print(meters, 'Не Подходит')
#     else:
#         print(meters, 'Подходит')
######################################################
# for number in [3, 7, 5, 6, 4]:
#     for power in [2, 3, 4]:
#         print(number ** power, end=' ')
#     print()
# тут print() и end=" " чисто для красивого вывода.
######################################################

#for number in [345, 19, 87, 1020, 421]:
#    if 100 < number < 999 and number % 5 == 0:
#        print(f"Вы победили, ваше число {number}")

numbers = [3,7,5]

while True:

 number = int(input('Новое число (или q для выхода): '))
 if number == 'q':
     break
 number = int(number)

 numbers.append(number)

 print('Текущий список чисел:', numbers)

 for otvet in numbers:

   print(f"{otvet}: квадрат={otvet**2}, куб={otvet**3}, степень4={otvet**4}")

 print()