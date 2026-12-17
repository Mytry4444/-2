import math
 
 
class RotationFigure:
    """Базовий клас: фігура обертання."""
 
    def __init__(self, name):
        self.name = name
 
    def show(self):
        print(f"Фігура обертання: {self.name}")
 
 
class Cone(RotationFigure):
    """Конус успадковує фігуру обертання."""
 
    def __init__(self, name, radius, height):
        super().__init__(name)
        self.radius = radius
        self.height = height
 
    def volume(self):
        return math.pi * self.radius ** 2 * self.height / 3
 
    def area(self):
        slant = math.hypot(self.radius, self.height)  # твірна
        return math.pi * self.radius * (self.radius + slant)
 
    def show(self):
        super().show()
        print(f"Радіус: {self.radius}")
        print(f"Висота: {self.height}")
        print(f"Об'єм: {self.volume():.2f}")
        print(f"Площа повної поверхні: {self.area():.2f}")
 
 
def input_text(prompt):
    while True:
        value = input(prompt).strip()
        if any(ch.isalpha() for ch in value):
            return value
        print("Помилка: введіть назву (вона має містити літери).")
 
 
def input_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Помилка: число має бути від {minimum} до {maximum}.")
 
 
def input_size(prompt):
    while True:
        try:
            value = float(input(prompt).strip().replace(",", "."))
        except ValueError:
            print("Помилка: потрібно ввести число.")
            continue
        if 0 < value <= 10000:
            return value
        print("Помилка: число має бути більше 0 і не більше 10000.")
 
 
def draw_cones(cones):
    """Малює кожен конус в окремому 3D-вікні."""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError:
        print("\nДля малюнка встановіть: pip install matplotlib")
        return
 
    for cone in cones:
        angle = np.linspace(0, 2 * np.pi, 60)
        
        r = np.concatenate([np.linspace(0, cone.radius, 15),
                            np.linspace(cone.radius, 0, 30)])
        z = np.concatenate([np.zeros(15),
                            np.linspace(0, cone.height, 30)])
 
        ax = plt.figure().add_subplot(projection="3d")
        ax.plot_surface(np.outer(r, np.cos(angle)),
                        np.outer(r, np.sin(angle)),
                        np.outer(z, np.ones_like(angle)),
                        color="orange")
 
        ax.set_title(f"{cone.name}: R = {cone.radius}, H = {cone.height}\n"
                     f"V = {cone.volume():.2f}, S = {cone.area():.2f}")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        ax.set_aspect("equal")  
 
    plt.show()
 
 
def main():
    count = input_int("Скільки об'єктів створити (1-3)? ", 1, 3)
 
    objects = []  
    for i in range(count):
        print(f"\n--- Об'єкт {i + 1} ---")
        choice = input_int("1 - фігура обертання, 2 - конус: ", 1, 2)
        name = input_text("Назва: ")
        if choice == 1:
            objects.append(RotationFigure(name))
        else:
            radius = input_size("Радіус: ")
            height = input_size("Висота: ")
            objects.append(Cone(name, radius, height))
 
    print("\n===== РЕЗУЛЬТАТ =====")
    for i, obj in enumerate(objects, start=1):
        print(f"\n{i}. Тип: {type(obj).__name__}")
        obj.show()
 
    cones = [obj for obj in objects if isinstance(obj, Cone)]
    if cones:
        draw_cones(cones)
 
 
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРоботу програми перервано.")
 
