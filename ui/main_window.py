import customtkinter as ctk
from tkinter import messagebox
from ui.client_form import ClientForm
#from ui.client_list import ClientList
from ui.client_cards_view import ClientCardsView
from services.n8n_service import send_client_to_n8n
from database.db import get_connection
from services.contact_history_service import register_contact
from ui.contact_history_window import ContactHistoryWindow

from tkinter import filedialog, messagebox
from services.export_service import export_clients_to_csv



class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Mini CRM")
        self.geometry("1000x600")
        self.minsize(900, 550)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=220)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.content = ctk.CTkFrame(self)
        self.content.grid(row=0, column=1, sticky="nsew")

        #self.client_list = ClientList(self.content)
        #self.client_list.pack(fill="both", expand=True)

        self.client_list = ClientCardsView(self.content)
        self.client_list.pack(fill="both", expand=True)


        ctk.CTkButton(
            self.sidebar,
            text="➕ Novo Cliente",
            command=self.open_form
        ).pack(pady=(30, 10), padx=20, fill="x")

        ctk.CTkButton(
            self.sidebar,
            text="📲 Entrar em contato",
            command=self.contact_client
        ).pack(pady=10, padx=20, fill="x")

        ctk.CTkButton(
            self.sidebar,
            text="📜 Ver Histórico",
            command=self.view_history
        ).pack(pady=10, padx=20, fill="x")

        ctk.CTkButton(
            self.sidebar,
            text="✏️ Editar Cliente",
            command=self.edit_client
        ).pack(pady=10, padx=20, fill="x")

        ctk.CTkButton(
            self.sidebar,
            text="🗑️ Excluir Cliente",
            fg_color="red",
            hover_color="#8b0000",
            command=self.delete_client
        ).pack(pady=10, padx=20, fill="x")

        ctk.CTkButton(
            self.sidebar,
            text="📤 Exportar CSV",
            fg_color="green",
            hover_color="#00ff00",
            command=self.export_csv
        ).pack(pady=(20, 10), padx=20, fill="x")

    def open_form(self):
        ClientForm(self, self.client_list)

    def contact_client(self):
        client = self.client_list.get_selected_client()
        if not client:
            messagebox.showwarning(
                "Atenção",
                "Selecione um cliente primeiro."
            )
            return

        client_id, name, phone, email = client

        message = (
            f"Contato enviado para {name}\n"
            f"Telefone: {phone}\n"
            f"Email: {email}"
        )

        success = send_client_to_n8n({
            "name": name,
            "phone": phone,
            "email": email
        })

        if success:
            # 🕒 REGISTRA NO HISTÓRICO
            register_contact(
                client_id=client_id,
                contact_type="Email",
                message=message
            )

            messagebox.showinfo(
                "Contato enviado",
                "O contato foi enviado e registrado no histórico."
            )
        else:
            messagebox.showerror(
                "Erro",
                "Não foi possível enviar o contato."
            )


    def edit_client(self):
        client = self.client_list.get_selected_client()
        if not client:
            messagebox.showwarning(
                "Atenção",
                "Selecione um cliente para editar."
            )
            return

        ClientForm(self, self.client_list, client)

    def delete_client(self):
        client = self.client_list.get_selected_client()
        if not client:
            messagebox.showwarning(
                "Atenção",
                "Selecione um cliente para excluir."
            )
            return

        confirm = messagebox.askyesno(
            "Confirmar exclusão",
            "Tem certeza que deseja excluir este cliente?"
        )

        if not confirm:
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM clients WHERE id = ?",
            (client[0],)
        )
        conn.commit()
        conn.close()

        self.client_list.refresh()

        messagebox.showinfo(
            "Sucesso",
            "Cliente excluído com sucesso."
        )

    def view_history(self):
        client = self.client_list.get_selected_client()
        if not client:
            from tkinter import messagebox
            messagebox.showwarning(
                "Atenção",
                "Selecione um cliente primeiro."
            )
            return

        from ui.contact_history_window import ContactHistoryWindow
        ContactHistoryWindow(self, client)

    def export_csv(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            title="Salvar arquivo CSV"
        )

        if not file_path:
            return

        try:
            export_clients_to_csv(file_path)
            messagebox.showinfo(
                "Exportação concluída",
                "Arquivo CSV exportado com sucesso!"
            )
        except Exception as e:
            messagebox.showerror(
                "Erro",
                f"Erro ao exportar CSV:\n{e}"
            )


