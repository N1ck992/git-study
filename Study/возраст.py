def age_category(age):  # возраст передаётся при вызове
    if 0 <= age <= 11:
        return "Ребёнок"
    elif 12 <= age <= 17:
        return "Подросток"
    elif 18 <= age <= 64:
        return "Взрослый"
    else:
        return "Пожилой"
