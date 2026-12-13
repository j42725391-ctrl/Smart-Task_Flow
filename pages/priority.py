import customtkinter as ctk
from tkinter import ttk

import database

from core.priority_engine import PriorityEngine
from components.header import PageHeader


class PriorityPage(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="transparent")

        PageHeader(
            self,
            "Priority Engine",
            "Intelligent task ranking using Heap and Priority Queue."
        ).pack(fill="x", pady=15)

        ctk.CTkLabel(
            self,
            text="Highest priority tasks are recommended first.",
            text_color="#94A3B8"
        ).pack(anchor="w", pady=10)

        ctk.CTkButton(
            self,
            text="↻ Refresh Ranking",
            command=self.refresh
        ).pack(anchor="w", pady=10)

        self.tree = ttk.Treeview(
            self,
            columns=(
                "Rank", "Task", "Priority",
                "Deadline", "Score"
            ),
            show="headings"
        )

        for col in self.tree["columns"]:

            self.tree.heading(col, text=col)
            self.tree.column(
                col,
                width=150,
                anchor="center"
            )

        self.tree.pack(fill="both", expand=True, pady=15)

        self.refresh()

    def refresh(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        engine = PriorityEngine()

        ranked = engine.generate_priority_queue(
            database.get_all_tasks()
        )

        for item in ranked:

            task = item["task"]

            self.tree.insert(
                "",
                "end",
                values=(
                    item["rank"],
                    task["title"],
                    task["priority"],
                    task["deadline"],
                    item["score"]
                )
            )