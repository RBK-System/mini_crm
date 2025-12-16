from database.db import get_connection


def register_contact(client_id: int, contact_type: str, message: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO contact_history (client_id, type, message)
        VALUES (?, ?, ?)
        """,
        (client_id, contact_type, message)
    )

    conn.commit()
    conn.close()


def get_contact_history(client_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT type, message, created_at
        FROM contact_history
        WHERE client_id = ?
        ORDER BY created_at DESC
        """,
        (client_id,)
    )

    rows = cursor.fetchall()
    conn.close()
    return rows
