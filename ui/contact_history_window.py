import customtkinter as ctk
from services.contact_history_service import get_contact_history


class ContactHistoryWindow(ctk.CTkToplevel):
    def __init__(self, master, client):
        super().__init__(master)

        self.client = client
        client_id, name, _, _ = client

        self.title(f"Histórico de Contatos - {name}")
        self.geometry("500x400")
        self.resizable(False, False)

        title_label = ctk.CTkLabel(
            self,
            text=f"Histórico de contatos — {name}",
            font=("Segoe UI", 16, "bold")
        )
        title_label.pack(pady=15)

        self.history_box = ctk.CTkTextbox(
            self,
            font=("Segoe UI", 12),
            wrap="word"
        )
        self.history_box.pack(
            padx=20,
            pady=10,
            fill="both",
            expand=True
        )

        self.history_box.configure(state="disabled")

        self.load_history(client_id)

    def load_history(self, client_id):
        history = get_contact_history(client_id)

        self.history_box.configure(state="normal")
        self.history_box.delete("1.0", "end")

        if not history:
            self.history_box.insert(
                "end",
                "Nenhum contato registrado para este cliente."
            )
        else:
            for contact_type, message, created_at in history:
                self.history_box.insert(
                    "end",
                    f"📅 {created_at}\n"
                    f"📧 Tipo: {contact_type}\n"
                    f"{message}\n"
                    f"{'-' * 40}\n\n"
                )

        self.history_box.configure(state="disabled")
