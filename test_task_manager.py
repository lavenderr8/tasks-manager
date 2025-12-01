from task_manager import TaskManager


def test_add_and_complete_task():
    tm = TaskManager()
    tm.add_task("Создать менеджер задач")
    tm.complete_task(0)

    assert tm.tasks[0]["completed"] is True
    assert tm.tasks[0]["description"] == "Создать менеджер задач"


def test_remove_task():
    tm = TaskManager()
    tm.add_task("Задача 1")
    tm.add_task("Задача 2")
    tm.remove_task(0)

    assert len(tm.tasks) == 1
    assert tm.tasks[0]["description"] == "Задача 2"


def test_save_and_load_tasks(tmp_path):
    filename = tmp_path / "tasks.json"

    tm = TaskManager()
    tm.add_task("Проверить JSON")
    tm.save_to_json(filename)

    tm2 = TaskManager()
    tm2.load_from_json(filename)

    assert tm2.tasks == tm.tasks
