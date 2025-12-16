import customtkinter as ctk
from tkinter import messagebox
from database.db import get_connection
from services.n8n_service import send_client_to_n8n


class ClientForm(ctk.CTkToplevel):
    def __init__(self, master, client_list, client=None):
        super().__init__(master)

        self.client_list = client_list
        self.client = client

        self.title("Cliente")
        self.geometry("400x450")
        self.resizable(False, False)

        self.name_entry = ctk.CTkEntry(self, placeholder_text="Nome")
        self.phone_entry = ctk.CTkEntry(self, placeholder_text="Telefone")
        self.email_entry = ctk.CTkEntry(self, placeholder_text="Email")
        self.notes_box = ctk.CTkTextbox(self, height=100)

        for widget in (
            self.name_entry,
            self.phone_entry,
            self.email_entry,
            self.notes_box
        ):
            widget.pack(padx=20, pady=10, fill="x")

        if client:
            self.load_client()

        ctk.CTkButton(
            self,
            text="Salvar",
            command=self.save
        ).pack(pady=20)

    def load_client(self):
        _, name, phone, email = self.client
        self.name_entry.insert(0, name)
        self.phone_entry.insert(0, phone)
        self.email_entry.insert(0, email)

    def save(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        notes = self.notes_box.get("1.0", "end").strip()

        # 🔒 Validação básica
        if not name:
            messagebox.showwarning(
                "Atenção",
                "O nome do cliente é obrigatório."
            )
            return

        conn = get_connection()
        cursor = conn.cursor()

        try:
            if self.client:
                cursor.execute(
                    """
                    UPDATE clients
                    SET name = ?, phone = ?, email = ?, notes = ?
                    WHERE id = ?
                    """,
                    (name, phone, email, notes, self.client[0])
                )
            else:
                cursor.execute(
                    """
                    INSERT INTO clients (name, phone, email, notes)
                    VALUES (?, ?, ?, ?)
                    """,
                    (name, phone, email, notes)
                )

                # 🔁 Envia para o n8n somente ao criar
                send_client_to_n8n({
                    "name": name,
                    "phone": phone,
                    "email": email
                })

            conn.commit()

        except Exception as e:
            conn.rollback()
            messagebox.showerror(
                "Erro",
                f"Ocorreu um erro ao salvar o cliente.\n\n{e}"
            )
            return

        finally:
            conn.close()

        self.client_list.refresh()

        messagebox.showinfo(
            "Sucesso",
            "Cliente salvo com sucesso!"
        )

        self.destroy()
