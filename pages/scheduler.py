import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime, date

import database

from core.scheduler import SmartScheduler
from components.header import PageHeader


class SchedulerPage(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="transparent")

        PageHeader(
            self,
            "Smart Scheduler",
            "Automatic task allocation using Greedy Algorithm."
        ).pack(fill="x", pady=15)

        controls = ctk.CTkFrame(
            self,
            fg_color="#172235",
            corner_radius=12
        )

        controls.pack(fill="x", pady=10)

        self.start = ctk.CTkEntry(
            controls,
            placeholder_text="Start HH:MM"
        )

        self.start.pack(side="left", padx=10, pady=15)
        self.start.insert(0, "09:00")

        self.end = ctk.CTkEntry(
            controls,
            placeholder_text="End HH:MM"
        )

        self.end.pack(side="left", padx=10, pady=15)
        self.end.insert(0, "17:00")

        ctk.CTkButton(
            controls,
            text="Generate Schedule",
            command=self.generate
        ).pack(side="left", padx=10)

        self.tree = ttk.Treeview(
            self,
            columns=(
                "Task", "Priority",
                "Start", "End", "Hours"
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

    def generate(self):

        try:

            start = datetime.strptime(
                self.start.get(),
                "%H:%M"
            )

            end = datetime.strptime(
                self.end.get(),
                "%H:%M"
            )

            if start >= end:
                raise ValueError(
                    "End time must be after start time."
                )

            scheduler = SmartScheduler()

            result = scheduler.generate_schedule(
                database.get_all_tasks(),
                self.start.get(),
                self.end.get()
            )

            for item in self.tree.get_children():
                self.tree.delete(item)

            database.clear_schedule()

            for item in result:

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        item["title"],
                        item["priority"],
                        item["start"],
                        item["end"],
                        item["hours"]
                    )
                )

                database.save_schedule(
                    item["task_id"],
                    date.today().isoformat(),
                    item["start"],
                    item["end"]
                )

            messagebox.showinfo(
                "Scheduler",
                f"{len(result)} tasks scheduled."
            )

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )