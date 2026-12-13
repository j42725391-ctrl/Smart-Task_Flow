import customtkinter as ctk


class StatCard(ctk.CTkFrame):

    def __init__(self, parent, title, value, color):

        super().__init__(
            parent,
            fg_color="#172235",
            corner_radius=12
        )

        ctk.CTkLabel(
            self,
            text=title,
            text_color="#94A3B8",
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=15, pady=(17, 5))

        ctk.CTkLabel(
            self,
            text=str(value),
            text_color=color,
            font=("Segoe UI", 28, "bold")
        ).pack(anchor="w", padx=15, pady=(0, 15))