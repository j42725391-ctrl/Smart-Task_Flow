import customtkinter as ctk

import database

from components.sidebar import Sidebar

from pages.dashboard import DashboardPage
from pages.tasks import TasksPage
from pages.priority import PriorityPage
from pages.scheduler import SchedulerPage
from pages.dependencies import DependenciesPage
from pages.analytics import AnalyticsPage


class SmartTaskFlow(ctk.CTk):

    def __init__(self):

        super().__init__()

        database.initialize_database()

        self.title(
            "Smart TaskFlow | Intelligent Task Management"
        )

        width = min(1350, self.winfo_screenwidth() - 40)
        height = min(850, self.winfo_screenheight() - 80)

        x = (self.winfo_screenwidth() - width) // 2
        y = (self.winfo_screenheight() - height) // 2

        self.geometry(
            f"{width}x{height}+{x}+{y}"
        )

        self.minsize(1000, 650)

        self.configure(fg_color="#0B1120")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = Sidebar(
            self,
            self.navigate
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.content = ctk.CTkFrame(
            self,
            fg_color="#0B1120",
            corner_radius=0
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=22,
            pady=18
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

        self.navigate("Dashboard")

    def navigate(self, page):

        for widget in self.content.winfo_children():
            widget.destroy()

        pages = {
            "Dashboard": DashboardPage,
            "My Tasks": TasksPage,
            "Priority Engine": PriorityPage,
            "Smart Scheduler": SchedulerPage,
            "Dependencies": DependenciesPage,
            "Analytics": AnalyticsPage
        }

        page_class = pages.get(page)

        if page_class:

            screen = page_class(self.content)

            screen.grid(
                row=0,
                column=0,
                sticky="nsew"
            )


if __name__ == "__main__":

    app = SmartTaskFlow()

    app.mainloop()