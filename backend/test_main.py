import pytest
from fastapi.testclient import TestClient
from main import app
from database import init_db, get_board, update_board
import os
import tempfile

@pytest.fixture
def client():
    # Use a temporary database for tests
    db_fd, db_path = tempfile.mkstemp()
    os.close(db_fd)
    # Override DB_PATH for testing
    import database
    original_path = database.DB_PATH
    database.DB_PATH = db_path
    init_db()
    yield TestClient(app)
    # Close any open connections
    import sqlite3
    conn = sqlite3.connect(db_path)
    conn.close()
    database.DB_PATH = original_path
    os.unlink(db_path)

def test_ping(client):
    response = client.get("/api/ping")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "pong"}

def test_get_board(client):
    response = client.get("/api/board")
    assert response.status_code == 200
    data = response.json()
    assert "columns" in data
    assert "cards" in data
    assert len(data["columns"]) == 5

def test_update_board(client):
    # Get current board
    response = client.get("/api/board")
    board = response.json()
    
    # Modify a column title
    board["columns"][0]["title"] = "Updated Backlog"
    
    # Update
    response = client.patch("/api/board", json=board)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    
    # Verify update
    response = client.get("/api/board")
    updated_board = response.json()
    assert updated_board["columns"][0]["title"] == "Updated Backlog"

def test_ai_check_no_key(client):
    response = client.post("/api/ai/check", json={"prompt": "What is 2+2?"})
    assert response.status_code == 500
    assert "not configured" in response.json()["detail"]

def test_ai_check_with_key(client, monkeypatch):
    # Mock the API key
    monkeypatch.setenv("OPENROUTER_API_KEY", "test_key")
    
    # Mock httpx.post
    import httpx
    original_post = httpx.post
    def mock_post(*args, **kwargs):
        class MockResponse:
            def raise_for_status(self):
                pass
            def json(self):
                return {"choices": [{"message": {"content": "4"}}]}
        return MockResponse()
    monkeypatch.setattr(httpx, "post", mock_post)
    
    response = client.post("/api/ai/check", json={"prompt": "What is 2+2?"})
    assert response.status_code == 200
    assert response.json() == {"response": "4"}

def test_ai_chat_with_key(client, monkeypatch):
    # Mock the API key
    monkeypatch.setenv("OPENROUTER_API_KEY", "test_key")
    
    # Mock httpx.post
    import httpx
    def mock_post(*args, **kwargs):
        class MockResponse:
            def raise_for_status(self):
                pass
            def json(self):
                return {"choices": [{"message": {"content": '{"response": "Added a new card", "board_updates": {"cards": {"new-card": {"id": "new-card", "title": "New Task", "details": "Details"}}}}'}}]}
        return MockResponse()
    monkeypatch.setattr(httpx, "post", mock_post)
    
    board = {"columns": [], "cards": {}}
    response = client.post("/api/ai/chat", json={"prompt": "Add a new task", "board": board})
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert data["board_updated"] == True