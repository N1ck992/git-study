# import math
# nums = int(input('Введите кол-во чисел: '))
# for number in range(nums):
#     x = float(input('Введите число: '))


#     if x > 0:
#         x = math.ceil(x)
#         print('x =', x, ' log(x)=', math.log(x))
#     else:
#         x = math.floor(x)
#         print('x =', x, ' exp(x)=', math.exp(x))

euro = int(input('Введите цену в евро: '))

euro_to_dollar = 1.25

d_to_rub = 60.87

rub = euro * euro_to_dollar * d_to_rub

print('Цена в рублях: ', rub)