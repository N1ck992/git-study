#

def rock_paper_scissors(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("Ничья!")
    elif (user_choice == 1 and computer_choice == 2) or \
         (user_choice == 2 and computer_choice == 3) or \
         (user_choice == 3 and computer_choice == 1):
        print("Вы выиграли!")
    else:
        print("Вы проиграли!")


def guess_the_number(secret, guess):
    if guess == secret:
        print("Угадал!")
        return True
    elif guess < secret:
        print("Больше")
    else:
        print("Меньше")
    return False


def main_menu():
    while True:
        choice = input("\n1 - Камень/Ножницы/Бумага\n2 - Угадай число\n0 - Выход\nВаш выбор: ")

        if choice == "1":
            user = int(input("Ваш выбор (1-камень, 2-ножницы, 3-бумага): "))
            comp = int(input("Выбор компьютера (1-3): "))
            rock_paper_scissors(user, comp)

        elif choice == "2":
            secret = int(input("Введите число для угадывания: "))
            while True:
                guess_input = input("Ваш вариант: ")

                if guess_input.strip() == "":
                    print("Вы ввели пустую строку. Введите число.")
                    continue

                try:
                    guess = int(guess_input)
                except ValueError:
                    print("Введите целое число!")
                    continue

                if guess_the_number(secret, guess):
                    break

        elif choice == "0":
            break

        else:
            print("Неверный ввод.")


main_menu()
