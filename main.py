import tkinter as tk
from tkinter import messagebox
from datetime import datetime

FILE_NAME = "tasks.txt"

class ToDo:
    def __init__(self, root):
        self.root = root
        self.root.title('To-Do')
        self.root.geometry('500x500')
        self.root.configure(bg="#AD9DFF")

        self.tasks = []
        self.load_tasks()
        self.setup_ui()
        self.refresh_listbox()

    def setup_ui(self):
        title_label = tk.Label(
            self.root,
            text='To-Do',
            font=('Helvetica', 22, 'bold'),
            bg='#AD9DFF'
        )
        title_label.pack(pady=10)

        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)

        self.task_entry = tk.Entry(input_frame, width=25)
        self.task_entry.pack(side='left', padx=5)

        self.date_entry = tk.Entry(input_frame, width=12)
        self.date_entry.insert(0, "2026-12-31")
        self.date_entry.pack(side='left', padx=5)

        tk.Button(input_frame, text='Add', command=self.add_task).pack(side='left')

        self.task_listbox = tk.Listbox(self.root, width=50, height=15)
        self.task_listbox.pack(pady=10)

        tk.Button(self.root, text='Done', command=self.mark_done).pack()
        tk.Button(self.root, text='Delete', command=self.delete_task).pack()
        tk.Button(self.root, text='Clear All', command=self.clear_all).pack()

    def save_tasks(self):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for task in self.tasks:
                f.write(f"{task['task']}|{task['date']}|{task['done']}\n")

    def load_tasks(self):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                for line in f:
                    name, date, done = line.strip().split("|")
                    self.tasks.append({
                        "task": name,
                        "date": date,
                        "done": done == "True"
                    })
        except FileNotFoundError:
            pass

    def refresh_listbox(self):
        self.task_listbox.delete(0, tk.END)
        today = datetime.today().date()

        for i, task in enumerate(self.tasks):
            date = datetime.strptime(task["date"], "%Y-%m-%d").date()
            days = (today - date).days

            if days > 0:
                color = "red"
                text = f"{task['task']} | Прошло {days} дней"
            elif days == 0:
                color = "orange"
                text = f"{task['task']} | Сегодня"
            else:
                color = "green"
                text = f"{task['task']} | Осталось {-days} дней"

            if task["done"]:
                text += " ✅"

            self.task_listbox.insert(tk.END, text)
            self.task_listbox.itemconfig(i, fg=color)

    def add_task(self):
        text = self.task_entry.get()
        date = self.date_entry.get()

        if not text or not date:
            messagebox.showwarning("Error")
            return

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except:
            messagebox.showerror("Error")
            return

        self.tasks.append({"task": text, "date": date, "done": False})
        self.save_tasks()
        self.refresh_listbox()

        self.task_entry.delete(0, tk.END)
        

    def get_selected_index(self):
        sel = self.task_listbox.curselection()
        return sel[0] if sel else None

    def mark_done(self):
        i = self.get_selected_index()
        if i is None:
            return
        self.tasks[i]["done"] = True
        self.save_tasks()
        self.refresh_listbox()

    def delete_task(self):
        i = self.get_selected_index()
        if i is None:
            return
        self.tasks.pop(i)
        self.save_tasks()
        self.refresh_listbox()

    def clear_all(self):
        self.tasks.clear()
        self.save_tasks()
        self.refresh_listbox()


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDo(root)
    root.mainloop()