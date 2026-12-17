
import pytest
import app as application


@pytest.fixture
def client(tmp_path, monkeypatch):
    db_path = tmp_path / "test_app.db"

    monkeypatch.setattr(
        application,
        "initialize_database",
        lambda: None
    )

    monkeypatch.setattr(
        "database.DATABASE_NAME",
        str(db_path)
    )

    from database import initialize_database
    initialize_database()

    application.app.config["TESTING"] = True

    with application.app.test_client() as test_client:
        yield test_client


def test_dashboard_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"SaaS Support Workflow Assistant" in response.data


def test_create_ticket(client):
    response = client.post(
        "/create-ticket",
        data={
            "customer_name": "John Smith",
            "customer_email": "john@example.com",
            "message": "API error 500"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"John Smith" in response.data


def test_create_ticket_missing_fields(client):
    response = client.post(
        "/create-ticket",
        data={
            "customer_name": "",
            "customer_email": "john@example.com",
            "message": "API error 500"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Please complete all fields." in response.data


def test_analyze_preview(client):
    response = client.post(
        "/analyze-preview",
        data={
            "message": "I cannot login to my account"
        }
    )

    assert response.status_code == 200
    assert b"Account / Login" in response.data
    assert b"Draft Customer Response" in response.data


def test_analyze_preview_empty_message(client):
    response = client.post(
        "/analyze-preview",
        data={"message": ""},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Enter a message to analyze." in response.data


def test_update_ticket_status(client):
    client.post(
        "/create-ticket",
        data={
            "customer_name": "John Smith",
            "customer_email": "john@example.com",
            "message": "API error 500"
        }
    )

    response = client.post(
        "/update-status/1",
        data={"status": "Resolved"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Resolved" in response.data


def test_invalid_ticket_status(client):
    response = client.post(
        "/update-status/1",
        data={"status": "Invalid"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Invalid ticket status." in response.data
