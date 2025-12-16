import csv
from database.db import get_connection


def export_clients_to_csv(file_path: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            c.id,
            c.name,
            c.phone,
            c.email,
            c.created_at,
            (
                SELECT MAX(ch.created_at)
                FROM contact_history ch
                WHERE ch.client_id = c.id
            ) AS last_contact
        FROM clients c
        ORDER BY c.id
        """
    )

    rows = cursor.fetchall()
    conn.close()

    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Nome",
            "Telefone",
            "Email",
            "Criado em",
            "Último contato"
        ])

        for row in rows:
            writer.writerow(row)
