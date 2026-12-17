class University:
    """Базовий клас: університет."""
 
    def __init__(self, university_name, city):
        self.university_name = university_name
        self.city = city
 
    def show(self):
        print(f"Університет: {self.university_name}")
        print(f"Місто: {self.city}")
 
 
class Faculty(University):
    """Факультет успадковує дані університету."""
 
    def __init__(self, university_name, city, faculty_name, dean):
        super().__init__(university_name, city)
        self.faculty_name = faculty_name
        self.dean = dean
 
    def show(self):
        super().show()
        print(f"Факультет: {self.faculty_name}")
        print(f"Декан: {self.dean}")
 
 
class Department(Faculty):
    """Кафедра успадковує дані факультету."""
 
    def __init__(self, university_name, city, faculty_name, dean,
                 department_name, head, teachers):
        super().__init__(university_name, city, faculty_name, dean)
        self.department_name = department_name
        self.head = head
        self.teachers = teachers
 
    def show(self):
        super().show()
        print(f"Кафедра: {self.department_name}")
        print(f"Завідувач: {self.head}")
        print(f"Кількість викладачів: {self.teachers}")
 
 

 
def input_text(prompt):
    """Рядок: не порожній, містить хоча б одну літеру."""
    while True:
        value = input(prompt).strip()
        if any(ch.isalpha() for ch in value):
            return value
        print("Помилка: введіть текст (не порожній і не лише цифри чи символи).")
 
 
def input_int(prompt, minimum, maximum):
    """Ціле число в заданому діапазоні."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Помилка: число має бути від {minimum} до {maximum}.")
 
 

 
def create_object():
    print("\n1 - Університет\n2 - Факультет\n3 - Кафедра")
    choice = input_int("Оберіть тип об'єкта: ", 1, 3)
 
    data = [input_text("Назва університету: "),
            input_text("Місто: ")]
    if choice == 1:
        return University(*data)
 
    data += [input_text("Назва факультету: "),
             input_text("ПІБ декана: ")]
    if choice == 2:
        return Faculty(*data)
 
    data += [input_text("Назва кафедри: "),
             input_text("ПІБ завідувача: "),
             input_int("Кількість викладачів: ", 1, 500)]
    return Department(*data)
 
 
def main():
    count = input_int("Скільки об'єктів створити (1-3)? ", 1, 3)
 
    
    objects = []
    for i in range(count):
        print(f"\n--- Об'єкт {i + 1} ---")
        objects.append(create_object())
 
    print("\n========== РЕЗУЛЬТАТ ==========")
    for i, obj in enumerate(objects, start=1):
        print(f"\n{i}. Тип: {type(obj).__name__}")
        
 
 
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРоботу програми перервано.")
 
