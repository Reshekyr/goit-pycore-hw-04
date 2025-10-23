# goit-pycore-hw-04

Домашня робота — Тема 6. Робота з файлами та модульна система

## Структура репозиторію
```
goit-pycore-hw-04/
├─ task1_total_salary.py
├─ task2_get_cats_info.py
├─ task3_tree.py
├─ task4_cli_bot.py
├─ requirements.txt
└─ data/
   ├─ salary.txt
   └─ cats.txt
```

## Завдання 1 — total_salary
```python
from task1_total_salary import total_salary
total, average = total_salary("data/salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
```

## Завдання 2 — get_cats_info
```python
from task2_get_cats_info import get_cats_info
print(get_cats_info("data/cats.txt"))
```

## Завдання 3 — Візуалізація структури директорії
Створіть та активуйте віртуальне оточення, встановіть залежності та запустіть:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python task3_tree.py ./
```

## Завдання 4 — Консольний бот
```bash
python task4_cli_bot.py
```
Підтримує команди: `hello`, `add <name> <phone>`, `change <name> <new_phone>`, `phone <name>`, `all`, `close`/`exit`.