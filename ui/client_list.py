import customtkinter as ctk
from database.db import get_connection


class ClientList(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.selected_client = None
        self.rows = []

        self.search_entry = ctk.CTkEntry(
            self,
            placeholder_text="Buscar cliente pelo nome"
        )
        self.search_entry.pack(
            padx=20,
            pady=(20, 10),
            fill="x"
        )
        self.search_entry.bind("<KeyRelease>", self.refresh)

        self.clients_box = ctk.CTkTextbox(
            self,
            height=300,
            font=("Segoe UI", 13)
        )
        self.clients_box.pack(
            padx=20,
            pady=10,
            fill="both",
            expand=True
        )

        self.clients_box.configure(state="disabled")
        self.clients_box.bind("<Button-1>", self.on_click)

        self.refresh()

    def refresh(self, event=None):
        search_text = self.search_entry.get().strip()

        conn = get_connection()
        cursor = conn.cursor()

        if search_text:
            cursor.execute(
                """
                SELECT id, name, phone, email
                FROM clients
                WHERE name LIKE ?
                ORDER BY id DESC
                """,
                (f"%{search_text}%",)
            )
        else:
            cursor.execute(
                """
                SELECT id, name, phone, email
                FROM clients
                ORDER BY id DESC
                """
            )

        self.rows = cursor.fetchall()
        conn.close()

        self.clients_box.configure(state="normal")
        self.clients_box.delete("1.0", "end")

        if not self.rows:
            self.clients_box.insert(
                "end",
                "Nenhum cliente encontrado."
            )
            self.clients_box.configure(state="disabled")
            self.selected_client = None
            return

        for index, (client_id, name, phone, email) in enumerate(self.rows):
            self.clients_box.insert(
                "end",
                f"    🆔 ID: {client_id}\n"
                f"{index + 1}. 👤 {name}\n"
                f"    📞 Telefone: {phone or '-'}\n"
                f"    📧 Email: {email or '-'}\n"
                f"{'-' * 42}\n\n"
            )

        self.clients_box.configure(state="disabled")

    def on_click(self, event):
        try:
            index = int(float(self.clients_box.index(f"@{event.x},{event.y}")))
            line = self.clients_box.get(f"{index}.0", f"{index}.end")

            selected_index = int(line.split(".")[0]) - 1
            self.selected_client = self.rows[selected_index]

        except Exception:
            self.selected_client = None

    def get_selected_client(self):
        return self.selected_client
