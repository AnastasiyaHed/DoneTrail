# DoneTrail

DoneTrail is a small Python command-line application for creating, tracking and completing personal tasks.

DoneTrail stores tasks in a JSON file and allows you to add tasks, view the task list, mark tasks as completed and delete tasks.

---

# DoneTrail

DoneTrail — это небольшое консольное приложение на Python для создания, отслеживания и завершения личных задач.

DoneTrail сохраняет задачи в JSON-файл и позволяет добавлять задачи, просматривать список, отмечать задачи как выполненные и удалять их.

---

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Store tasks in a JSON file
- Automatically generate task IDs
- Save task creation date and time
- Handle missing tasks with a custom exception

## Возможности

- Добавление новых задач
- Просмотр всех задач
- Отметка задач как выполненных
- Удаление задач
- Хранение задач в JSON-файле
- Автоматическая генерация ID задачи
- Сохранение даты и времени создания задачи
- Обработка отсутствующих задач через собственное исключение

---

## Technologies

- Python
- JSON
- pathlib
- dataclasses
- datetime
- command-line arguments
- custom exceptions
- type hints

## Технологии

- Python
- JSON
- pathlib
- dataclasses
- datetime
- аргументы командной строки
- собственные исключения
- type hints

---

## Project Structure

```text
donetrail/
│
├── donetrail.py
├── donetrail.json
├── README.md
└── .gitignore
```

## Структура проекта

```text
donetrail/
│
├── donetrail.py
├── donetrail.json
├── README.md
└── .gitignore
```

---

## Usage

Run commands from the project folder.

## Использование

Команды нужно запускать из папки проекта.

---

### Add a task

```bash
python donetrail.py add "Learn Flask"
```

### Добавить задачу

```bash
python donetrail.py add "Learn Flask"
```

---

### View all tasks

```bash
python donetrail.py list
```

### Посмотреть все задачи

```bash
python donetrail.py list
```

---

### Mark a task as completed

```bash
python donetrail.py done 1
```

### Отметить задачу как выполненную

```bash
python donetrail.py done 1
```

---

### Delete a task

```bash
python donetrail.py delete 1
```

### Удалить задачу

```bash
python donetrail.py delete 1
```

---

## Example Output

```text
1. [ ] Learn Flask | created: 2026-05-14 14:30:00
2. [x] Repeat Python OOP | created: 2026-05-14 14:45:00
```

## Пример вывода

```text
1. [ ] Learn Flask | created: 2026-05-14 14:30:00
2. [x] Repeat Python OOP | created: 2026-05-14 14:45:00
```

---

## Data Storage

Tasks are stored in the `donetrail.json` file.

Example:

```json
[
  {
    "id": 1,
    "title": "Learn Flask",
    "done": false,
    "created_at": "2026-05-14 14:30:00"
  }
]
```

## Хранение данных

Задачи сохраняются в файл `donetrail.json`.

Пример:

```json
[
  {
    "id": 1,
    "title": "Learn Flask",
    "done": false,
    "created_at": "2026-05-14 14:30:00"
  }
]
```

---

## Error Handling

If the user tries to mark or delete a task that does not exist, the program raises a custom `TaskNotFoundError`.

## Обработка ошибок

Если пользователь пытается отметить или удалить задачу, которой не существует, программа использует собственное исключение `TaskNotFoundError`.

---

## What This Project Demonstrates

This project demonstrates basic object-oriented programming in Python, working with JSON files, command-line arguments, dataclasses, custom exceptions and simple project structure.

## Что показывает этот проект

Этот проект демонстрирует базовое объектно-ориентированное программирование на Python, работу с JSON-файлами, аргументами командной строки, dataclass, собственными исключениями и простой структурой проекта.