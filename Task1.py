import tkinter as tk
from tkinter import messagebox
import sqlite3

class TodoApp:
    def __init__(self, master):
        self.master = master
        master.title("My To-Do List")

        self.conn = sqlite3.connect('todo_list.db')
        self.cursor = self.conn.cursor()
        self.create_table()

        # GUI elements
        self.task_input = tk.Entry(master, width=40,bg="#99E3EC",borderwidth=7)
        self.task_input.pack(padx=10,pady=10,ipadx=7,ipady=4)

        self.add_button = tk.Button(master, text="Add Task",borderwidth=10, bg="#246CB4",fg='White',command=self.add_task)
        self.add_button.pack(padx=5,pady=5)

        self.task_listbox = tk.Listbox(master, width=50, borderwidth= 7 , height=15,bg="#16406A",fg='white')
        self.task_listbox.pack(padx=10,pady=10)

        # To store Checkbutton variables for each task
        self.task_vars = {}

        self.mark_complete_button = tk.Button(master, text="Mark Completed", borderwidth=7, bg="#32D0B0", fg='black' ,command=self.mark_task_completed)
        self.mark_complete_button.pack(pady=5)

        self.delete_button = tk.Button(master, text="Delete Task", borderwidth=7 , bg="#C13F75", fg='white' ,command=self.delete_task)
        self.delete_button.pack(pady=5)

        self.load_tasks()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_description TEXT NOT NULL,
                completed INTEGER DEFAULT 0
            )
        ''')
        self.conn.commit()

    def add_task(self):
        task = self.task_input.get().strip()
        if task:
            self.cursor.execute("INSERT INTO tasks (task_description, completed) VALUES (?, 0)", (task,))
            self.conn.commit()
            self.task_input.delete(0, tk.END)
            self.load_tasks()
        else:
            messagebox.showwarning("Warning", "Task description cannot be empty!")

    def load_tasks(self):
        self.task_listbox.delete(0, tk.END)
        self.task_vars.clear() # Clear existing checkbutton variables

        self.cursor.execute("SELECT id, task_description, completed FROM tasks")
        tasks = self.cursor.fetchall()

        for i, (task_id, description, completed) in enumerate(tasks):
            # For marking complete, we'll store the task ID in the listbox for easy retrieval
            # and potentially use a different display method (e.g., strike-through text or a separate checkbox column)
            
            # Simple approach: prefix with [X] or [ ]
            status_prefix = "[✅] " if completed == 1 else "[ ] "
            self.task_listbox.insert(tk.END, f"{status_prefix}{description}")
            self.task_listbox.itemconfig(tk.END, {'fg': 'gray' if completed == 1 else 'white'})
            self.task_listbox.item_data = (task_id, description, completed) # Storing data with the item

    def mark_task_completed(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            # Retrieve the full task string from the listbox
            selected_task_text = self.task_listbox.get(selected_index)

            # Extract the actual task description (remove [ ] or [X])
            task_description = selected_task_text[4:] # Skip "[ ] " or "[X] "

            self.cursor.execute("UPDATE tasks SET completed = 1 WHERE task_description = ?", (task_description,))
            self.conn.commit()
            self.load_tasks()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to mark as completed.")

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            selected_task_text = self.task_listbox.get(selected_index)
            task_description = selected_task_text[4:] # Skip "[ ] " or "[X] "

            self.cursor.execute("DELETE FROM tasks WHERE task_description = ?", (task_description,))
            self.conn.commit()
            self.load_tasks()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def __del__(self):
        self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    root.config(bg='#123456')
    app = TodoApp(root)
    root.mainloop()