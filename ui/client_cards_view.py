import customtkinter as ctk
from database.db import get_connection
from ui.client_card import ClientCard


class ClientCardsView(ctk.CTkScrollableFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=0)

        self.selected_card = None
        self.selected_client = None
        self.cards = []

        self.refresh()

    def refresh(self):
        for card in self.cards:
            card.destroy()

        self.cards.clear()
        self.selected_card = None
        self.selected_client = None

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, name, phone, email FROM clients ORDER BY id DESC"
        )
        rows = cursor.fetchall()
        conn.close()

        for client in rows:
            card = ClientCard(self, client, self.on_card_selected)
            card.pack(
                fill="x",
                padx=20,
                pady=10
            )
            self.cards.append(card)

    def on_card_selected(self, selected_card):
        if self.selected_card:
            self.selected_card.set_selected(False)

        self.selected_card = selected_card
        self.selected_client = selected_card.client
        selected_card.set_selected(True)

    def get_selected_client(self):
        return self.selected_client
