import math
from typing import TypeVar
 
T = TypeVar("T")  # "шаблонний" тип
 
 
def find_in_range(array: list[T], low: T, high: T) -> list[T]:
    """Повертає елементи масиву з діапазону [low, high]."""
    return [item for item in array if low <= item <= high]
 
 
def to_float(text):
    value = float(text.replace(",", "."))
    if not math.isfinite(value):  # відсікаємо nan та inf
        raise ValueError
    return value
 
 
def to_word(text):
    if not text:
        raise ValueError
    return text
 
 
def input_value(prompt, convert):
    """Питає, доки не введуть правильне значення."""
    while True:
        try:
            return convert(input(prompt).strip())
        except ValueError:
            print("Помилка: неправильне значення, спробуйте ще раз.")
 
 
def input_int(prompt, minimum, maximum):
    while True:
        value = input_value(prompt, int)
        if minimum <= value <= maximum:
            return value
        print(f"Помилка: число має бути від {minimum} до {maximum}.")
 
 
def main():
    types = {1: int, 2: to_float, 3: to_word}
 
    while True:
        print("\n1 - цілі числа\n2 - дробові числа\n3 - рядки\n0 - вихід")
        choice = input_int("Ваш вибір: ", 0, 3)
        if choice == 0:
            break
        convert = types[choice]
 
        size = input_int("Кількість елементів (1-20): ", 1, 20)
        array = [input_value(f"Елемент {i + 1}: ", convert)
                 for i in range(size)]
 
        low = input_value("Нижня межа: ", convert)
        high = input_value("Верхня межа: ", convert)
        while high < low:
            print("Помилка: верхня межа менша за нижню.")
            high = input_value("Верхня межа: ", convert)
 
        result = find_in_range(array, low, high)
        print(f"\nМасив: {array}")
        print(f"Діапазон: від {low} до {high}")
        print(f"Знайдено: {result if result else 'нічого'}")
 
 
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРоботу програми перервано.")
 
