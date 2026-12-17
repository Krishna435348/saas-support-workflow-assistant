
import sqlite3

DATABASE_NAME = "support_tickets.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL,
            message TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def create_ticket(customer_name, customer_email, message, category, priority):
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO tickets (
            customer_name,
            customer_email,
            message,
            category,
            priority
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        customer_name,
        customer_email,
        message,
        category,
        priority
    ))

    ticket_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return ticket_id


def get_all_tickets():
    connection = get_connection()

    tickets = connection.execute("""
        SELECT * FROM tickets
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()

    return [dict(ticket) for ticket in tickets]


def update_ticket_status(ticket_id, status):
    allowed_statuses = ["Open", "In Progress", "Resolved"]

    if status not in allowed_statuses:
        raise ValueError("Invalid ticket status")

    connection = get_connection()

    cursor = connection.execute("""
        UPDATE tickets
        SET status = ?
        WHERE id = ?
    """, (status, ticket_id))

    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()

    return updated
