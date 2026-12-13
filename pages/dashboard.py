import customtkinter as ctk

import database

from components.header import PageHeader
from components.stat_card import StatCard


class DashboardPage(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="transparent")

        self.grid_columnconfigure(0, weight=1)

        PageHeader(
            self,
            "Dashboard",
            "Your intelligent productivity control center."
        ).grid(row=0, column=0, sticky="ew", pady=15)

        total, completed, pending, overdue = (
            database.get_statistics()
        )

        cards = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        cards.grid(row=1, column=0, sticky="ew", pady=15)

        cards.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        values = [
            ("TOTAL TASKS", total, "#F1F5F9"),
            ("COMPLETED", completed, "#10B981"),
            ("PENDING", pending, "#F59E0B"),
            ("OVERDUE", overdue, "#EF4444")
        ]

        for i, (title, value, color) in enumerate(values):

            StatCard(
                cards, title, value, color
            ).grid(
                row=0,
                column=i,
                sticky="nsew",
                padx=5
            )

        percentage = (
            completed / total * 100 if total else 0
        )

        progress_card = ctk.CTkFrame(
            self,
            fg_color="#172235",
            corner_radius=12
        )

        progress_card.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=15
        )

        ctk.CTkLabel(
            progress_card,
            text="Overall Productivity",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", padx=20, pady=15)

        progress = ctk.CTkProgressBar(
            progress_card,
            progress_color="#10B981"
        )

        progress.pack(fill="x", padx=20, pady=10)
        progress.set(percentage / 100)

        ctk.CTkLabel(
            progress_card,
            text=f"{percentage:.1f}% Completed",
            text_color="#10B981"
        ).pack(anchor="w", padx=20, pady=10)

        recent = ctk.CTkFrame(
            self,
            fg_color="#172235",
            corner_radius=12
        )

        recent.grid(
            row=3,
            column=0,
            sticky="ew",
            pady=15
        )

        ctk.CTkLabel(
            recent,
            text="Recent Tasks",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", padx=20, pady=15)

        for task in database.get_all_tasks()[:7]:

            ctk.CTkLabel(
                recent,
                text=(
                    f"{task['title']}     |     "
                    f"{task['priority']}     |     "
                    f"{task['status']}"
                )
            ).pack(anchor="w", padx=20, pady=7)