import customtkinter as ctk
from tkinter import messagebox

import database

from core.dependency_graph import DependencyGraph
from components.header import PageHeader


class DependenciesPage(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="transparent")

        PageHeader(
            self,
            "Task Dependencies",
            "Manage relationships using Graph algorithms."
        ).pack(fill="x", pady=15)

        self.tasks = database.get_all_tasks()

        if len(self.tasks) < 2:

            ctk.CTkLabel(
                self,
                text="Add at least two tasks first.",
                text_color="#94A3B8"
            ).pack(pady=30)

            return

        self.options = {
            f"{t['task_id']} - {t['title']}": t["task_id"]
            for t in self.tasks
        }

        ctk.CTkLabel(
            self,
            text="Prerequisite Task"
        ).pack(anchor="w", pady=5)

        self.first = ctk.CTkComboBox(
            self,
            values=list(self.options.keys()),
            width=350
        )

        self.first.pack(anchor="w", pady=8)

        ctk.CTkLabel(
            self,
            text="Dependent Task"
        ).pack(anchor="w", pady=5)

        self.second = ctk.CTkComboBox(
            self,
            values=list(self.options.keys()),
            width=350
        )

        self.second.pack(anchor="w", pady=8)

        ctk.CTkButton(
            self,
            text="Add Dependency",
            command=self.add
        ).pack(anchor="w", pady=15)

        ctk.CTkLabel(
            self,
            text="Execution Order",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", pady=15)

        self.output = ctk.CTkTextbox(
            self,
            height=220
        )

        self.output.pack(fill="both", expand=True)

        self.show_order()

    def add(self):

        try:

            a = self.options[self.first.get()]
            b = self.options[self.second.get()]

            if a == b:
                raise ValueError(
                    "A task cannot depend on itself."
                )

            graph = DependencyGraph()

            for edge in database.get_dependencies():

                graph.add_edge(
                    edge["task_id"],
                    edge["dependent_task_id"]
                )

            graph.add_edge(a, b)

            if graph.detect_cycle():
                raise ValueError(
                    "Circular dependency detected."
                )

            database.add_dependency(a, b)

            messagebox.showinfo(
                "Success",
                "Dependency added."
            )

            self.show_order()

        except (ValueError, KeyError) as error:

            messagebox.showerror(
                "Dependency Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

    def show_order(self):

        graph = DependencyGraph()

        for edge in database.get_dependencies():

            graph.add_edge(
                edge["task_id"],
                edge["dependent_task_id"]
            )

        order = graph.topological_sort()

        self.output.delete("1.0", "end")

        task_map = {
            t["task_id"]: t["title"]
            for t in self.tasks
        }

        if order is None:

            self.output.insert(
                "end",
                "Circular dependency detected."
            )

        elif not order:

            self.output.insert(
                "end",
                "No dependencies added yet."
            )

        else:

            for task_id in order:

                self.output.insert(
                    "end",
                    f"→ {task_map.get(task_id, task_id)}\n"
                )