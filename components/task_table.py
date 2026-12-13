import customtkinter as ctk
from tkinter import ttk


class TaskTable(ctk.CTkFrame):

    def __init__(self, parent, columns, widths=None):

        super().__init__(
            parent,
            fg_color="#172235",
            corner_radius=12
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings"
        )

        for index, col in enumerate(columns):

            self.tree.heading(col, text=col)

            width = widths[index] if widths else 130

            self.tree.column(
                col,
                width=width,
                anchor="center"
            )

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )