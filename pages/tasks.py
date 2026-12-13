import customtkinter as ctk

from tkinter import ttk, messagebox
from datetime import datetime

import database

from components.header import PageHeader


class TasksPage(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="transparent")

        PageHeader(
            self,
            "My Tasks",
            "Create, update and manage your activities."
        ).pack(fill="x", pady=15)

        toolbar = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        toolbar.pack(fill="x", pady=10)

        ctk.CTkButton(
            toolbar,
            text="+ Add New Task",
            command=self.add_task
        ).pack(side="left")

        self.search = ctk.CTkEntry(
            toolbar,
            placeholder_text="Search tasks...",
            width=220
        )

        self.search.pack(side="right")

        self.search.bind(
            "<KeyRelease>",
            lambda event: self.refresh()
        )

        self.tree = ttk.Treeview(
            self,
            columns=(
                "ID", "Title", "Category",
                "Priority", "Deadline", "Hours", "Status"
            ),
            show="headings"
        )

        widths = [50, 170, 100, 90, 110, 70, 100]

        for col, width in zip(
            self.tree["columns"], widths
        ):

            self.tree.heading(col, text=col)
            self.tree.column(
                col,
                width=width,
                anchor="center"
            )

        self.tree.pack(fill="both", expand=True, pady=10)

        buttons = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        buttons.pack(fill="x", pady=10)

        ctk.CTkButton(
            buttons,
            text="Edit",
            command=self.edit_task
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            buttons,
            text="Complete",
            fg_color="#10B981",
            command=self.complete_task
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            buttons,
            text="Delete",
            fg_color="#EF4444",
            command=self.delete_task
        ).pack(side="left", padx=5)

        self.refresh()

    def refresh(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        query = self.search.get().lower()

        for task in database.get_all_tasks():

            if query and query not in task["title"].lower():
                continue

            self.tree.insert(
                "",
                "end",
                values=(
                    task["task_id"],
                    task["title"],
                    task["category"],
                    task["priority"],
                    task["deadline"],
                    task["estimated_hours"],
                    task["status"]
                )
            )

    def task_dialog(self, existing=None):

        dialog = ctk.CTkToplevel(self)

        dialog.title("Task Details")
        dialog.geometry("430x590")
        dialog.transient(self.winfo_toplevel())
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text="Edit Task" if existing else "Create Task",
            font=("Segoe UI", 23, "bold")
        ).pack(pady=20)

        def make_entry(label, value=""):

            ctk.CTkLabel(
                dialog,
                text=label
            ).pack(anchor="w", padx=30)

            field = ctk.CTkEntry(
                dialog,
                width=360
            )

            field.pack(pady=7)
            field.insert(0, str(value or ""))

            return field

        title = make_entry(
            "Task Title",
            existing["title"] if existing else ""
        )

        description = make_entry(
            "Description",
            existing["description"] if existing else ""
        )

        deadline = make_entry(
            "Deadline (YYYY-MM-DD)",
            existing["deadline"] if existing else ""
        )

        hours = make_entry(
            "Estimated Hours",
            existing["estimated_hours"] if existing else "2"
        )

        ctk.CTkLabel(dialog, text="Category").pack()

        category = ctk.CTkComboBox(
            dialog,
            values=[
                "Student", "Personal",
                "Professional", "Project"
            ],
            width=360
        )

        category.pack(pady=7)

        category.set(
            existing["category"] if existing else "Student"
        )

        ctk.CTkLabel(dialog, text="Priority").pack()

        priority = ctk.CTkComboBox(
            dialog,
            values=["Critical", "High", "Medium", "Low"],
            width=360
        )

        priority.pack(pady=7)

        priority.set(
            existing["priority"] if existing else "Medium"
        )

        def save():

            try:

                if not title.get().strip():
                    raise ValueError("Task title required.")

                datetime.strptime(
                    deadline.get(),
                    "%Y-%m-%d"
                )

                duration = float(hours.get())

                if duration <= 0:
                    raise ValueError("Hours must be positive.")

                values = (
                    title.get().strip(),
                    description.get(),
                    category.get(),
                    priority.get(),
                    deadline.get(),
                    duration
                )

                if existing:

                    database.update_task(
                        *values,
                        existing["task_id"]
                    )

                else:

                    database.add_task(*values)

                dialog.destroy()
                self.refresh()

            except ValueError as error:

                messagebox.showerror(
                    "Invalid Input",
                    str(error),
                    parent=dialog
                )

        ctk.CTkButton(
            dialog,
            text="Save Task",
            width=360,
            command=save
        ).pack(pady=15)

    def add_task(self):
        self.task_dialog()

    def get_selected(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Selection",
                "Please select a task."
            )
            return None

        task_id = self.tree.item(
            selected[0]
        )["values"][0]

        return next(
            (
                task for task in database.get_all_tasks()
                if task["task_id"] == task_id
            ),
            None
        )

    def edit_task(self):

        task = self.get_selected()

        if task:
            self.task_dialog(task)

    def complete_task(self):

        task = self.get_selected()

        if task:

            database.update_task_status(
                task["task_id"],
                "Completed"
            )

            self.refresh()

    def delete_task(self):

        task = self.get_selected()

        if task and messagebox.askyesno(
            "Confirm",
            "Delete this task?"
        ):

            database.delete_task(task["task_id"])
            self.refresh()