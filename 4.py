import math
from typing import Generic, TypeVar
 
T = TypeVar("T", int, float)  # тип першого числа
U = TypeVar("U", int, float)  # тип другого числа
 
 
class Pair(Generic[T, U]):
    """Шаблонний клас: пара чисел різних (або однакових) типів."""
 
    def __init__(self, first: T, second: U):
        self.first = first
        self.second = second
 
    def show(self):
        print(f"Перше число:  {self.first} ({type(self.first).__name__})")
        print(f"Друге число:  {self.second} ({type(self.second).__name__})")
 
    def total(self):
        return self.first + self.second
 
    def maximum(self):
        return max(self.first, self.second)
 
    def swap(self) -> "Pair[U, T]":
        """Нова пара з числами, поміняними місцями."""
        return Pair(self.second, self.first)
 
 
def to_int(text):
    value = int(text)
    if abs(value) > 10**12:
        raise ValueError
    return value
 
 
def to_float(text):
    value = float(text.replace(",", "."))
    if not math.isfinite(value) or abs(value) > 10**12:
        raise ValueError
    return value
 
 
def input_value(prompt, convert):
    while True:
        try:
            return convert(input(prompt).strip())
        except ValueError:
            print("Помилка: неправильне або завелике значення.")
 
 
def input_choice(prompt, allowed):
    while True:
        value = input(prompt).strip()
        if value in allowed:
            return value
        print(f"Помилка: введіть один із варіантів: {', '.join(allowed)}.")
 
 
def input_number(label):
    kind = input_choice(f"Тип {label} числа (1 - ціле, 2 - дробове): ",
                        ["1", "2"])
    convert = to_int if kind == "1" else to_float
    return input_value(f"Значення {label} числа: ", convert)
 
 
def main():
    while True:
        print("\n===== НОВА ПАРА =====")
        pair = Pair(input_number("першого"), input_number("другого"))
 
        print("\n----- РЕЗУЛЬТАТ -----")
        pair.show()
        print(f"Сума:         {pair.total()}")
        print(f"Більше число: {pair.maximum()}")
        print("\nПісля обміну місцями:")
        pair.swap().show()
 
        if input_choice("\nСтворити ще одну пару? (1 - так, 0 - ні): ",
                        ["1", "0"]) == "0":
            break
 
 
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРоботу програми перервано.")
 
