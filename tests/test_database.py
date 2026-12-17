
import sqlite3
import pytest

import database


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test_support.db"

    monkeypatch.setattr(database, "DATABASE_NAME", str(db_path))

    database.initialize_database()

    return db_path


def test_database_initialization(test_db):
    connection = sqlite3.connect(test_db)

    result = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='tickets'"
    ).fetchone()

    connection.close()

    assert result is not None


def test_create_ticket(test_db):
    ticket_id = database.create_ticket(
        "John Smith",
        "john@example.com",
        "API error 500",
        "API / Integration",
        "High"
    )

    assert ticket_id == 1


def test_get_all_tickets(test_db):
    database.create_ticket(
        "John Smith",
        "john@example.com",
        "API error 500",
        "API / Integration",
        "High"
    )

    tickets = database.get_all_tickets()

    assert len(tickets) == 1
    assert tickets[0]["customer_name"] == "John Smith"


def test_default_ticket_status(test_db):
    database.create_ticket(
        "John Smith",
        "john@example.com",
        "API error 500",
        "API / Integration",
        "High"
    )

    tickets = database.get_all_tickets()

    assert tickets[0]["status"] == "Open"


def test_update_ticket_status(test_db):
    ticket_id = database.create_ticket(
        "John Smith",
        "john@example.com",
        "API error 500",
        "API / Integration",
        "High"
    )

    result = database.update_ticket_status(ticket_id, "Resolved")

    assert result is True
    assert database.get_all_tickets()[0]["status"] == "Resolved"


def test_invalid_ticket_status(test_db):
    with pytest.raises(ValueError):
        database.update_ticket_status(1, "Invalid Status")


def test_update_nonexistent_ticket(test_db):
    result = database.update_ticket_status(999, "Resolved")

    assert result is False
