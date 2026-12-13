import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, parent, navigate):

        super().__init__(
            parent,
            width=230,
            corner_radius=0,
            fg_color="#111827"
        )

        self.grid_propagate(False)

        ctk.CTkLabel(
            self,
            text="⚡ TaskFlow",
            font=("Segoe UI", 25, "bold")
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self,
            text="INTELLIGENT WORKSPACE",
            text_color="#94A3B8",
            font=("Segoe UI", 10, "bold")
        ).pack(pady=(0, 30))

        menus = [
            ("▦", "Dashboard"),
            ("☷", "My Tasks"),
            ("⚡", "Priority Engine"),
            ("◷", "Smart Scheduler"),
            ("⇄", "Dependencies"),
            ("▤", "Analytics")
        ]

        for icon, name in menus:

            ctk.CTkButton(
                self,
                text=f"  {icon}    {name}",
                height=45,
                anchor="w",
                fg_color="transparent",
                hover_color="#23334A",
                command=lambda n=name: navigate(n)
            ).pack(fill="x", padx=12, pady=4)

        ctk.CTkLabel(
            self,
            text="SMART TASKFLOW\nVersion 2.0",
            text_color="#94A3B8"
        ).pack(side="bottom", pady=25)