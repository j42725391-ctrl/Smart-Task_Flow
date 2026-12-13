import customtkinter as ctk
import tkinter as tk
from tkinter import ttk

import database

from components.sidebar import Sidebar

from pages.dashboard import DashboardPage
from pages.tasks import TasksPage
from pages.priority import PriorityPage
from pages.scheduler import SchedulerPage
from pages.dependencies import DependenciesPage
from pages.analytics import AnalyticsPage


# ==========================================
# GLOBAL THEME CONFIGURATION
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Application Colors
BG = "#0B1120"
SIDEBAR = "#111C30"
CARD = "#172438"

TEXT = "#F8FAFC"
MUTED = "#CBD5E1"

ACCENT = "#3B82F6"
BORDER = "#334155"


class SmartTaskFlow(ctk.CTk):

    def __init__(self):

        super().__init__()

        # Database Initialization
        database.initialize_database()

        # Window Configuration
        self.title(
            "Smart TaskFlow | Intelligent Task Management System"
        )

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        width = min(1400, screen_width - 60)
        height = min(900, screen_height - 100)

        x = (screen_width - width) // 2
        y = (screen_height - height) // 2

        self.geometry(
            f"{width}x{height}+{x}+{y}"
        )

        self.minsize(1000, 650)

        self.configure(
            fg_color=BG
        )

        # Default Font
        self.option_add(
            "*Font",
            ("Segoe UI", 10)
        )

        # Configure Grid
        self.grid_columnconfigure(
            0,
            weight=0
        )

        self.grid_columnconfigure(
            1,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

        # Setup Table Styling
        self.setup_table_style()

        # Sidebar
        self.sidebar = Sidebar(
            self,
            self.navigate
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # Main Content Area
        self.content = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=18
        )

        self.content.grid_columnconfigure(
            0,
            weight=1
        )

        self.content.grid_rowconfigure(
            0,
            weight=1
        )

        # Initial Page
        self.navigate("Dashboard")

    # ======================================
    # TABLE STYLING
    # ======================================

    def setup_table_style(self):

        style = ttk.Style(self)

        style.theme_use("clam")

        style.configure(
            "Treeview",

            background="#142238",

            foreground="#F8FAFC",

            fieldbackground="#142238",

            rowheight=38,

            font=("Segoe UI", 10),

            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",

            background="#233650",

            foreground="#FFFFFF",

            font=("Segoe UI", 10, "bold"),

            padding=(10, 12),

            relief="flat"
        )

        style.map(
            "Treeview",

            background=[
                ("selected", "#2563EB")
            ],

            foreground=[
                ("selected", "#FFFFFF")
            ]
        )

        style.map(
            "Treeview.Heading",

            background=[
                ("active", "#334B6B")
            ],

            foreground=[
                ("active", "#FFFFFF")
            ]
        )

    # ======================================
    # PAGE NAVIGATION
    # ======================================

    def navigate(self, page):

        # Remove Previous Page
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

            screen = page_class(
                self.content
            )

            screen.grid(
                row=0,
                column=0,
                sticky="nsew"
            )

    # ======================================
    # APPLICATION CLOSE
    # ======================================

    def on_close(self):

        self.destroy()


# ==========================================
# MAIN APPLICATION
# ==========================================

if __name__ == "__main__":

    app = SmartTaskFlow()

    app.protocol(
        "WM_DELETE_WINDOW",
        app.on_close
    )

    app.mainloop()