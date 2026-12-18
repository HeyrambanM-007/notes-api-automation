
import pytest
import app as notes_app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(notes_app, "notes", [])
    monkeypatch.setattr(notes_app, "next_id", 1)

    notes_app.app.config["TESTING"] = True

    with notes_app.app.test_client() as client:
        yield client


# Test 1: Check API health
def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


# Test 2: Get all notes
def test_get_all_notes(client):
    response = client.get("/notes")

    assert response.status_code == 200
    assert response.json == []


# Test 3: Create a note
def test_create_note(client):
    response = client.post(
        "/notes",
        json={"text": "Learn CI/CD"}
    )

    assert response.status_code == 201
    assert response.json == {
        "id": 1,
        "text": "Learn CI/CD"
    }


# Test 4: Create note without text
def test_create_note_without_text(client):
    response = client.post("/notes", json={})

    assert response.status_code == 400
    assert response.json == {
        "error": "text is required"
    }


# Test 5: Create note with empty text
def test_create_note_with_empty_text(client):
    response = client.post(
        "/notes",
        json={"text": "   "}
    )

    assert response.status_code == 400


# Test 6: Check notes after creation
def test_notes_list_after_creation(client):
    client.post(
        "/notes",
        json={"text": "Practice Python"}
    )

    response = client.get("/notes")

    assert response.status_code == 200
    assert response.json == [
        {"id": 1, "text": "Practice Python"}
    ]


# Test 7: Create multiple notes
def test_multiple_notes(client):
    client.post("/notes", json={"text": "First note"})
    client.post("/notes", json={"text": "Second note"})

    response = client.get("/notes")

    assert response.status_code == 200
    assert len(response.json) == 2

