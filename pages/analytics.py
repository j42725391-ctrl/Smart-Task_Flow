import customtkinter as ctk

from components.header import PageHeader
from components.stat_card import StatCard

import database


class AnalyticsPage(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent, fg_color="transparent")

        PageHeader(
            self,
            "Productivity Analytics",
            "Analyze task completion and performance."
        ).pack(fill="x", pady=15)

        total, completed, pending, overdue = (
            database.get_statistics()
        )

        percentage = (
            completed / total * 100 if total else 0
        )

        values = [
            ("Total Tasks", total, "#F1F5F9"),
            ("Completed", completed, "#10B981"),
            ("Pending", pending, "#F59E0B"),
            ("Overdue", overdue, "#EF4444"),
            ("Completion Rate", f"{percentage:.1f}%", "#6366F1")
        ]

        for title, value, color in values:

            StatCard(
                self,
                title,
                value,
                color
            ).pack(fill="x", pady=7)

        ctk.CTkLabel(
            self,
            text="Priority Distribution",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", pady=15)

        tasks = database.get_all_tasks()

        for priority in [
            "Critical", "High", "Medium", "Low"
        ]:

            count = sum(
                1 for t in tasks
                if t["priority"] == priority
            )

            ctk.CTkLabel(
                self,
                text=f"{priority}: {count} tasks",
                text_color="#F1F5F9"
            ).pack(anchor="w", pady=4)