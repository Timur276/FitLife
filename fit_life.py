# Проект FitLife - MVP версия 1.0
WATER_PER_KG = 30
CONV_LITERS = 1000


user_name = input("Введите ваше имя: ").title()
user_age = int(input("Введите ваш возраст (только целые числа): "))


def imt_calculation():
    """Функция рассчитывает ИМТ и суточную норму воды."""
    user_weight = float(
        input("Введите ваш вес (в кг): ").replace(',', '.')
    )
    user_height = float(
        input("Введите ваш рост (в метрах, например 1.75): ").replace(',', '.')
    )
    # формула расчёта индекса массы тела
    bmi = user_weight / (user_height ** 2)
    water_ml = user_weight * WATER_PER_KG
    water_l = water_ml / CONV_LITERS
    print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
    print(f"Твой Индекс Массы Тела: {round(bmi, 1)}")
    print(f"Рекомендуемая норма воды: {round(water_l, 1)} л. в день")


imt_calculation()
print("Расчет окончен. Будьте здоровы!")
