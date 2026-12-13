# Арифметические операции

def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно.")
    return a / b


def average(numbers: list) -> float:
    if not numbers:
        raise ValueError("Список чисел пуст.")
    return sum(numbers) / len(numbers)


# Вывод главного меню

def show_menu():
    print("\n=== КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР PYTHON ===")
    print("1 — Сложение")
    print("2 — Вычитание")
    print("3 — Умножение")
    print("4 — Деление")
    print("5 — Среднее арифметическое")
    print("6 — Помощь")
    print("0 — Выход")


def main():
    # Словарь доступных операций
    operations = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide
    }

    while True:
        show_menu()

        choice = input("Выберите номер операции: ").strip()

        if choice == "0":
            print("Программа завершена.")
            break
        if choice == "6":
            print("Выберите номер нужной операции.")
            print("Для среднего вводите числа через пробел.")
            print("Для выхода введите 0.")
            continue
        if choice not in operations and choice != "5":
            print("Ошибка: неверный пункт меню. Введите номер от 0 до 6.")
            continue

        try:
            if choice == "5":
                data = input("Введите числа через пробел: ")

                if not data.strip():
                    print("Ошибка: список чисел пуст.")
                    continue

                numbers = list(map(float, data.split()))
                result = average(numbers)

            else:
                a = float(input("Введите первое число: "))
                b = float(input("Введите второе число: "))
                result = operations[choice](a, b)

            print("Результат:", result)

        except ZeroDivisionError as error:
            print("Ошибка:", error)

        except ValueError:
            print("Ошибка: необходимо вводить числа.")


if __name__ == "__main__":
    main()