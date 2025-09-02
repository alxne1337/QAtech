import pytest
from fastapi import status
import uuid

def test_create_answer_for_question(client):
    question_response = client.post("/api/v1/questions/", json={"text": "What is Python?"})
    question_id = question_response.json()["id"]
    
    user_id = str(uuid.uuid4())
    answer_data = {"text": "A programming language", "user_id": user_id}
    response = client.post(f"/api/v1/answers/questions/{question_id}/answers", json=answer_data)
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["text"] == answer_data["text"]
    assert data["user_id"] == user_id
    assert data["question_id"] == question_id

def test_create_answer_for_nonexistent_question(client):
    user_id = str(uuid.uuid4())
    answer_data = {"text": "A programming language", "user_id": user_id}
    response = client.post("/api/v1/answers/questions/999/answers", json=answer_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_get_answer(client):
    question_response = client.post("/api/v1/questions/", json={"text": "What is Python?"})
    question_id = question_response.json()["id"]
    
    user_id = str(uuid.uuid4())
    answer_data = {"text": "A programming language", "user_id": user_id}
    answer_response = client.post(f"/api/v1/answers/questions/{question_id}/answers", json=answer_data)
    answer_id = answer_response.json()["id"]
    
    response = client.get(f"/api/v1/answers/{answer_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == answer_id
    assert data["text"] == answer_data["text"]

def test_delete_answer(client):
    question_response = client.post("/api/v1/questions/", json={"text": "What is Python?"})
    question_id = question_response.json()["id"]
    
    user_id = str(uuid.uuid4())
    answer_data = {"text": "A programming language", "user_id": user_id}
    answer_response = client.post(f"/api/v1/answers/questions/{question_id}/answers", json=answer_data)
    answer_id = answer_response.json()["id"]
    
    delete_response = client.delete(f"/api/v1/answers/{answer_id}")
    assert delete_response.status_code == status.HTTP_200_OK
    
    get_response = client.get(f"/api/v1/answers/{answer_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND