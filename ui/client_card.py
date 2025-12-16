import customtkinter as ctk


class ClientCard(ctk.CTkFrame):
    def __init__(self, master, client, on_select):
        super().__init__(
            master,
            corner_radius=12,
            border_width=2
        )

        self.client = client
        self.on_select = on_select
        self.selected = False

        client_id, name, phone, email = client

        self.configure(border_color="#2a2a2a")

        self.bind("<Button-1>", self.select)

        self.name_label = ctk.CTkLabel(
            self,
            text=f"👤 {name}",
            font=("Segoe UI", 15, "bold")
        )
        self.name_label.pack(anchor="w", padx=15, pady=(10, 2))
        self.name_label.bind("<Button-1>", self.select)

        self.phone_label = ctk.CTkLabel(
            self,
            text=f"📞 {phone or '-'}"
        )
        self.phone_label.pack(anchor="w", padx=15)
        self.phone_label.bind("<Button-1>", self.select)

        self.email_label = ctk.CTkLabel(
            self,
            text=f"📧 {email or '-'}"
        )
        self.email_label.pack(anchor="w", padx=15, pady=(0, 10))
        self.email_label.bind("<Button-1>", self.select)

    def select(self, event=None):
        self.on_select(self)

    def set_selected(self, value: bool):
        self.selected = value
        if value:
            self.configure(border_color="#1f6aa5")
        else:
            self.configure(border_color="#2a2a2a")
