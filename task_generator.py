import tkinter as tk
from tkinter import messagebox, ttk
import random
import json
import os

DATA_FILE = "tasks.json"

PRESET_TASKS = [
    {"type": "учёба", "task": "Прочитать статью"},
    {"type": "учёба", "task": "Решить 5 задач по математике"},
    {"type": "учёба", "task": "Выучить 10 новых слов"},
    {"type": "спорт", "task": "Сделать зарядку"},
    {"type": "спорт", "task": "Пробежать 3 км"},
    {"type": "спорт", "task": "Отжаться 30 раз"},
    {"type": "работа", "task": "Ответить на письма"},
    {"type": "работа", "task": "Составить отчёт"},
    {"type": "работа", "task": "Провести созвон с командой"},
]

class TaskGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("500x450")

        self.history = []
        self.load_history()

        # Фрейм фильтрации
        filter_frame = tk.LabelFrame(root, text="Фильтр по типу задачи", padx=10, pady=5)
        filter_frame.pack(fill="x", padx=10, pady=5)

        self.filter_var = tk.StringVar(value="все")
        tk.Radiobutton(filter_frame, text="Все", variable=self.filter_var,
                       value="все", command=self.update_history_display).pack(side="left")
        tk.Radiobutton(filter_frame, text="Учёба", variable=self.filter_var,
                       value="учёба", command=self.update_history_display).pack(side="left")
        tk.Radiobutton(filter_frame, text="Спорт", variable=self.filter_var,
                       value="спорт", command=self.update_history_display).pack(side="left")
        tk.Radiobutton(filter_frame, text="Работа", variable=self.filter_var,
                       value="работа", command=self.update_history_display).pack(side="left")

        # Кнопка генерации
        gen_frame = tk.Frame(root)
        gen_frame.pack(fill="x", padx=10, pady=5)
        tk.Button(gen_frame, text="Сгенерировать задачу", command=self.generate_task).pack(side="left")

        # История
        hist_frame = tk.LabelFrame(root, text="История сгенерированных задач", padx=10, pady=5)
        hist_frame.pack(fill="both", expand=True, padx=10, pady=5)

        scrollbar = tk.Scrollbar(hist_frame)
        scrollbar.pack(side="right", fill="y")

        self.history_listbox = tk.Listbox(hist_frame, height=10, yscrollcommand=scrollbar.set)
        self.history_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=self.history_listbox.yview)

        # Добавление своей задачи
        add_frame = tk.LabelFrame(root, text="Добавить свою задачу", padx=10, pady=5)
        add_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(add_frame, text="Тип:").grid(row=0, column=0, sticky="e")
        self.new_type_var = tk.StringVar(value="учёба")
        type_menu = ttk.Combobox(add_frame, textvariable=self.new_type_var,
                                 values=["учёба", "спорт", "работа"], state="readonly", width=10)
        type_menu.grid(row=0, column=1, padx=5)

        tk.Label(add_frame, text="Задача:").grid(row=0, column=2, sticky="e")
        self.new_task_entry = tk.Entry(add_frame, width=25)
        self.new_task_entry.grid(row=0, column=3, padx=5)

        tk.Button(add_frame, text="Добавить в список", command=self.add_custom_task).grid(row=0, column=4, padx=5)

        self.update_history_display()

    def load_history(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                self.history = json.load(f)
        else:
            self.history = []

    def save_history(self):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def generate_task(self):
        task = random.choice(PRESET_TASKS)
        self.history.append(task)
        self.save_history()
        self.update_history_display()

    def add_custom_task(self):
        task_text = self.new_task_entry.get().strip()
        if not task_text:
            messagebox.showwarning("Ошибка ввода", "Задача не может быть пустой!")
            return

        new_task = {
            "type": self.new_type_var.get(),
            "task": task_text
        }
        self.history.append(new_task)
        self.save_history()
        self.new_task_entry.delete(0, tk.END)
        self.update_history_display()

    def update_history_display(self):
        self.history_listbox.delete(0, tk.END)
        filter_type = self.filter_var.get()

        for entry in self.history:
            if filter_type == "все" or entry["type"] == filter_type:
                display_text = f"[{entry['type']}] {entry['task']}"
                self.history_listbox.insert(tk.END, display_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()