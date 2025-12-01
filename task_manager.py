import json


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, description: str):
        """Добавляет новую задачу в список"""
        task = {"description": description, "completed": False}
        self.tasks.append(task)

    def complete_task(self, index: int):
        """Отмечает задачу как выполненную по её индексу"""
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
        else:
            raise IndexError("Задача с таким номером не существует.")

    def remove_task(self, index: int):
        """Удаляет задачу по индексу"""
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
        else:
            raise IndexError("Задача с таким номером не существует.")

    def save_to_json(self, filename: str):
        """Сохраняет задачи в JSON файл"""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=4, ensure_ascii=False)

    def load_from_json(self, filename: str):
        """Загружает задачи из JSON файла"""
        with open(filename, "r", encoding="utf-8") as f:
            self.tasks = json.load(f)

    def list_tasks(self):
        """Выводит все задачи, которые сейчас есть в списке"""
        if not self.tasks:
            print("Список задач пуст.")
        else:
            for i, task in enumerate(self.tasks, start=1):
                status = "✔" if task["completed"] else "✖"
                print(f"{i}. {task['description']} - {status}")


def menu():
    """Пользовательское меню"""
    tm = TaskManager()

    while True:
        print("\n~Меню управления задачами~")
        print("1. Добавить задачу")
        print("2. Показать все задачи")
        print("3. Отметить задачу как выполненную")
        print("4. Удалить задачу")
        print("5. Сохранить в JSON")
        print("6. Загрузить из JSON")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            desc = input("Введите название задачи: ")
            tm.add_task(desc)
            print("Задача добавлена!")

        elif choice == "2":
            tm.list_tasks()

        elif choice == "3":
            try:
                num = int(input("Введите номер задачи: ")) - 1
                tm.complete_task(num)
                print("Задача отмечена как выполненная.")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "4":
            try:
                num = int(input("Введите номер задачи: ")) - 1
                tm.remove_task(num)
                print("Задача удалена.")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "5":
            filename = input("Введите имя файла (например tasks.json): ")
            tm.save_to_json(filename)
            print("Сохранено!")

        elif choice == "6":
            filename = input("Введите имя файла: ")
            try:
                tm.load_from_json(filename)
                print("Файл загружен!")
            except FileNotFoundError:
                print("Файл не найден.")

        elif choice == "0":
            print("Вы вышли из системы.")
            break

        else:
            print("Неверный ввод, попробуйте снова.")


if __name__ == "__main__":
    menu()
