def greeting():
    print('Привет!')

print('Добро пожаловать!')

while True:
    a = input('Зайдёте? Да/Нет: ').strip().lower()
    # Убираем лишние пробелы в начале и конце строки .strip()
    # Преобразует все буквы строки в строчные (маленькие) .lower() 
    # Пример text = "ПрИвЕт"
    # print(text.lower())
    # привет
    if a == 'да':
        greeting()
    elif a == 'нет':
        print('Хорошего дня!')
        break
    else:
        print('Пожалуйста, введите "Да" или "Нет".')