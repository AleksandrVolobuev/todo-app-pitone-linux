import tkinter as tk
from tkinter import messagebox
import json, os, sys

# --- Правильный путь к файлу с задачами ---
if getattr(sys, 'frozen', False):
    # Приложение собрано PyInstaller
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # Скрипт запускается напрямую
    BASE_DIR = os.path.dirname(__file__)

DATA_FILE = os.path.join(BASE_DIR, "tasks.json")

# --- Загрузка и сохранение задач ---
def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_tasks():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

# --- Анимация подсветки новой задачи ---
def animate_task(index, steps=10):
    start_color = (255, 235, 59)  # яркий жёлтый
    end_color = (183, 219, 37)    # цвет списка (#b7db25)
    for i in range(steps):
        ratio = i / steps
        r = int(start_color[0]*(1-ratio) + end_color[0]*ratio)
        g = int(start_color[1]*(1-ratio) + end_color[1]*ratio)
        b = int(start_color[2]*(1-ratio) + end_color[2]*ratio)
        color = f"#{r:02x}{g:02x}{b:02x}"
        listbox.itemconfig(index, bg=color)
        root.update()
        root.after(30)

# --- Функции управления задачами ---
def add_task():
    text = entry.get().strip()
    if not text:
        return
    tasks.append(text)
    listbox.insert(tk.END, text)
    entry.delete(0, tk.END)
    save_tasks()
    animate_task(listbox.size() - 1)

def delete_task():
    try:
        index = listbox.curselection()[0]
        del tasks[index]
        listbox.delete(index)
        save_tasks()
    except IndexError:
        messagebox.showwarning("Удаление", "Выберите задачу для удаления!")

def clear_all():
    if messagebox.askyesno("Очистить всё", "Удалить все задачи?"):
        tasks.clear()
        listbox.delete(0, tk.END)
        save_tasks()

# --- Цветовая палитра ---
colors = ["#0a2004", "#7dbd07", "#589507", "#396f04", "#b7db25"]

# --- Главное окно ---
root = tk.Tk()
root.title("Планировщик задач")
root.geometry("300x500")
root.minsize(300, 400)
root.configure(bg=colors[0])

# --- Frame для ввода ---
frame = tk.Frame(root, bg=colors[0])
frame.pack(pady=10, fill=tk.X)

entry = tk.Entry(frame, bg="#ffffff", fg=colors[0], font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

add_btn = tk.Button(frame, text="Добавить", command=add_task, bg=colors[1], fg="white", relief=tk.FLAT)
add_btn.pack(side=tk.LEFT, padx=5)

# --- Frame для списка ---
list_frame = tk.Frame(root, bg=colors[0])
list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

listbox = tk.Listbox(list_frame, font=("Arial", 12),
                     bg=colors[4], fg=colors[0],
                     selectbackground=colors[2],
                     selectforeground="white")
listbox.pack(fill=tk.BOTH, expand=True)

# --- Frame для кнопок снизу ---
btn_frame = tk.Frame(root, bg=colors[0])
btn_frame.pack(fill=tk.X, padx=5, pady=5)

del_btn = tk.Button(btn_frame, text="Удалить выбранное", command=delete_task,
                    bg=colors[3], fg="white", relief=tk.FLAT)
del_btn.pack(side=tk.TOP, pady=5, fill=tk.X)

clear_btn = tk.Button(btn_frame, text="Очистить всё", command=clear_all,
                      bg=colors[2], fg="white", relief=tk.FLAT)
clear_btn.pack(side=tk.TOP, pady=5, fill=tk.X)

# --- Загрузка сохранённых задач ---
tasks = load_tasks()
for t in tasks:
    listbox.insert(tk.END, t)

root.mainloop()
