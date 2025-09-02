import pytest
from fastapi import status

def test_create_question(client):
    response = client.post("/api/v1/questions/", json={"text": "What is Python?"})
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["text"] == "What is Python?"
    assert "id" in data
    assert "created_at" in data

def test_get_questions(client):
    # Сначала создаем вопрос
    client.post("/api/v1/questions/", json={"text": "What is Python?"})
    
    response = client.get("/api/v1/questions/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_question_not_found(client):
    response = client.get("/api/v1/questions/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_delete_question(client):
    # Сначала создаем вопрос
    create_response = client.post("/api/v1/questions/", json={"text": "To be deleted"})
    question_id = create_response.json()["id"]
    
    # Удаляем вопрос
    delete_response = client.delete(f"/api/v1/questions/{question_id}")
    assert delete_response.status_code == status.HTTP_200_OK
    
    # Проверяем, что вопрос удален
    get_response = client.get(f"/api/v1/questions/{question_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND

def test_create_question_empty_text(client):
    response = client.post("/api/v1/questions/", json={"text": ""})
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY