import customtkinter as ctk


class PageHeader(ctk.CTkFrame):

    def __init__(self, parent, title, subtitle):

        super().__init__(
            parent,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 27, "bold"),
            text_color="#F1F5F9"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self,
            text=subtitle,
            font=("Segoe UI", 12),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=5)