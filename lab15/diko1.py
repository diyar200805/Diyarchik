"""Вариант 1. Учёт учебных задач (консольное приложение).

Хранение данных: JSON-файл tasks.json (список словарей).
Задача: {"title": str, "priority": "низкий|средний|высокий", "status": "не выполнена|выполнена"}
"""
import json
import os

DATA_FILE = "tasks.json"
PRIORITIES = ("низкий", "средний", "высокий")
STATUS_TODO = "не выполнена"
STATUS_DONE = "выполнена"
STATUSES = (STATUS_TODO, STATUS_DONE)


# ---------- Загрузка / сохранение ----------
def load_tasks(path=DATA_FILE):
    """Загружает задачи из JSON. Нет файла -> пустой список."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            tasks = json.load(f)
    except json.JSONDecodeError:
        raise ValueError(f"Файл {path} повреждён (некорректный JSON)")
    if not isinstance(tasks, list):
        raise ValueError("Ожидался список задач")
    for task in tasks:
        validate_task(task)
    return tasks


def save_tasks(tasks, path=DATA_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


# ---------- Проверка и обработка ----------
def validate_task(task):
    """Проверяет задачу, при ошибке бросает ValueError."""
    if not isinstance(task, dict):
        raise ValueError("Задача должна быть словарём")
    title = task.get("title")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название задачи не может быть пустым")
    if task.get("priority") not in PRIORITIES:
        raise ValueError(f"Неизвестный приоритет: {task.get('priority')!r}. "
                         f"Допустимо: {', '.join(PRIORITIES)}")
    if task.get("status") not in STATUSES:
        raise ValueError(f"Неизвестный статус: {task.get('status')!r}. "
                         f"Допустимо: {', '.join(STATUSES)}")


def add_task(tasks, title, priority):
    """Добавляет новую задачу со статусом «не выполнена»."""
    task = {"title": title.strip(), "priority": priority.strip().lower(),
            "status": STATUS_TODO}
    validate_task(task)
    tasks.append(task)
    return task


def mark_done(tasks, number):
    """Отмечает задачу по номеру (с 1) выполненной."""
    if not 1 <= number <= len(tasks):
        raise ValueError(f"Нет задачи с номером {number}")
    tasks[number - 1]["status"] = STATUS_DONE
    return tasks[number - 1]


def count_done(tasks):
    count = 0
    for task in tasks:
        if task["status"] == STATUS_DONE:
            count += 1
    return count


def done_ratio(tasks):
    """Доля выполненных задач, 0.0 для пустого списка."""
    if not tasks:
        return 0.0
    return count_done(tasks) / len(tasks)


# ---------- Вывод ----------
def print_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "[x]" if task["status"] == STATUS_DONE else "[ ]"
        print(f"{i}. {mark} {task['title']} (приоритет: {task['priority']})")


def print_stats(tasks):
    print(f"Всего задач: {len(tasks)}")
    print(f"Выполнено: {count_done(tasks)}")
    print(f"Доля выполненных: {done_ratio(tasks):.0%}")


# ---------- Меню ----------
MENU = """
=== Учёт учебных задач ===
1. Показать задачи
2. Добавить задачу
3. Отметить задачу выполненной
4. Статистика
0. Выход (с сохранением)"""


def main():
    try:
        tasks = load_tasks()
    except ValueError as err:
        print("Ошибка загрузки:", err)
        return
    while True:
        print(MENU)
        choice = input("Выберите пункт: ").strip()
        try:
            if choice == "1":
                print_tasks(tasks)
            elif choice == "2":
                title = input("Название: ")
                priority = input(f"Приоритет ({'/'.join(PRIORITIES)}): ")
                add_task(tasks, title, priority)
                save_tasks(tasks)
                print("Задача добавлена.")
            elif choice == "3":
                print_tasks(tasks)
                number = int(input("Номер задачи: "))
                mark_done(tasks, number)
                save_tasks(tasks)
                print("Задача отмечена выполненной.")
            elif choice == "4":
                print_stats(tasks)
            elif choice == "0":
                save_tasks(tasks)
                print("Данные сохранены. До свидания!")
                break
            else:
                print("Неизвестный пункт меню.")
        except ValueError as err:
            print("Ошибка:", err)


if __name__ == "__main__":
    main()