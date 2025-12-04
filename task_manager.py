import json


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, description: str):
        """Добавляет новую задачу в список"""
        task = {"description": description, "completed": False}
        self.tasks.append(task)
        print("Задача добавлена!")

    def list_tasks(self):
        """Выводит все задачи, которые сейчас есть в списке"""
        if not self.tasks:
            print("Список задач пуст.")
            return

        print("Список задач:")
        for i, task in enumerate(self.tasks, start=1):
            status = "✔" if task["completed"] else "✘"
            print(f"{i}. {task['description']} - {status}")

    def complete_task(self, index: int):
        """Отмечает задачу как выполненную по её индексу"""
        try:
            self.tasks[index]["completed"] = True
            print("Задача отмечена как выполненная!")
        except IndexError:
            print("Ошибка: задачи с таким номером не существует.")

    def remove_task(self, index: int):
        """Удаляет задачу по индексу"""
        try:
            self.tasks.pop(index)
            print("Задача удалена!")
        except IndexError:
            print("Ошибка: задачи с таким номером не существует.")

    def save_to_json(self, filename: str):
        """Сохраняет задачи в JSON файл"""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, indent=4, ensure_ascii=False)
        print("Сохранено!")

    def load_from_json(self, filename: str):
        """Загружает задачи из JSON файла"""
        try:
            with open(filename, "r", encoding="utf-8") as f:
                self.tasks = json.load(f)
            print("Задачи загружены!")
        except FileNotFoundError:
            print("Ошибка: файл не найден.")
        except json.JSONDecodeError:
            print("Ошибка: неправильный формат JSON.")


def custom_menu():
    """Пользовательское меню"""
    tm = TaskManager()

    menu = {
        "1": ["Добавить задачу",
              lambda: tm.add_task(input("Введите название задачи: "))],
        "2": ["Показать все задачи",
              tm.list_tasks],
        "3": ["Отметить задачу как выполненную",
              lambda: tm.complete_task(int(input("Введите номер задачи: ")) - 1)],
        "4": ["Удалить задачу",
              lambda: tm.remove_task(int(input("Введите номер задачи: ")) - 1)],
        "5": ["Сохранить список в JSON",
              lambda: tm.save_to_json(input("Введите имя файла: "))],
        "6": ["Загрузить список из JSON",
              lambda: tm.load_from_json(input("Введите имя файла: "))]
    }

    while True:
        print("\n~Меню~")
        for key, (text, _) in menu.items():
            print(f"{key}. {text}")
        print("0. Выход")

        choice = input("Введите номер пункта меню: ")

        if choice == "0":
            print("Вы вышли из программы.")
            break

        if choice in menu:
            try:
                menu[choice][1]()
            except ValueError:
                print("Ошибка: введено не число.")
        else:
            print("Неизвестный пункт меню.")


if __name__ == "__main__":
    custom_menu()
