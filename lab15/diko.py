"""Вариант 9. Анализ слов в тексте (консольное приложение).

Хранение данных: text.json  {"text": "..."} и result.json (результат анализа).
Игнорируются регистр и знаки препинания (дополнительное задание).
"""
import json
import os
import re

DATA_FILE = "text.json"
RESULT_FILE = "result.json"


# ---------- Загрузка / сохранение ----------
def load_text(path=DATA_FILE):
    """Загружает текст из JSON. Нет файла -> пустая строка."""
    if not os.path.exists(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        raise ValueError(f"Файл {path} повреждён (некорректный JSON)")
    if not isinstance(data, dict) or not isinstance(data.get("text"), str):
        raise ValueError('Ожидался JSON вида {"text": "..."}')
    return data["text"]


def save_text(text, path=DATA_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"text": text}, f, ensure_ascii=False, indent=2)


def save_result(result, path=RESULT_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)


# ---------- Обработка ----------
def split_words(text):
    """Слова в нижнем регистре без знаков препинания (дефис и апостроф внутри слова сохраняются)."""
    if not isinstance(text, str):
        raise ValueError("Текст должен быть строкой")
    return re.findall(r"\w+(?:[-']\w+)*", text.lower())


def count_words(words):
    count = 0
    for _ in words:
        count += 1
    return count


def frequency(words):
    """Частотный словарь {слово: количество}."""
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def most_common(freq):
    """Самое частое слово: (слово, число) или None для пустого словаря.
    При равенстве частот выбирается первое по алфавиту (результат воспроизводим)."""
    if not freq:
        return None
    best = min(freq.items(), key=lambda item: (-item[1], item[0]))
    return best


def analyze(text):
    words = split_words(text)
    freq = frequency(words)
    return {"total": count_words(words), "unique": len(freq),
            "frequency": freq, "most_common": most_common(freq)}


# ---------- Вывод ----------
def print_result(result):
    print(f"Всего слов: {result['total']}")
    print(f"Уникальных слов: {result['unique']}")
    if result["most_common"] is None:
        print("Самое частое слово: нет (текст пуст)")
        return
    word, n = result["most_common"]
    print(f"Самое частое слово: «{word}» ({n})")
    print("Частотный словарь:")
    ordered = sorted(result["frequency"].items(), key=lambda it: (-it[1], it[0]))
    for w, c in ordered:
        print(f"  {w}: {c}")


MENU = """
=== Анализ слов в тексте ===
1. Ввести новый текст
2. Показать текущий текст
3. Анализировать текст
4. Сохранить результат анализа в result.json
0. Выход (с сохранением текста)"""


def main():
    try:
        text = load_text()
    except ValueError as err:
        print("Ошибка загрузки:", err)
        return
    result = None
    while True:
        print(MENU)
        choice = input("Выберите пункт: ").strip()
        try:
            if choice == "1":
                text = input("Введите текст: ")
                save_text(text)
                print("Текст сохранён.")
            elif choice == "2":
                print(text if text else "Текст пуст.")
            elif choice == "3":
                result = analyze(text)
                print_result(result)
            elif choice == "4":
                if result is None:
                    result = analyze(text)
                save_result(result)
                print("Результат сохранён в", RESULT_FILE)
            elif choice == "0":
                save_text(text)
                print("Данные сохранены. До свидания!")
                break
            else:
                print("Неизвестный пункт меню.")
        except ValueError as err:
            print("Ошибка:", err)


if __name__ == "__main__":
    main()