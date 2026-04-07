# tests/test_app.py
import pytest
from fastapi.test import APITestClient
from app import app

@pytest.mark.asyncio
async def test_create_task():
    client = APITestClient(app)
    task_data = {"title": "Test Task", "description": "Test Description"}
    response = await client.post("/tasks/", json=task_data)
    assert response.status_code == 201
    assert response.json() == task_data

@pytest.mark.asyncio
async def test_read_tasks():
    client = APITestClient(app)
    response = await client.get("/tasks/")
    assert response.status_code == 200
    assert len(response.json()) > 0

@pytest.mark.asyncio
async def test_read_task():
    client = APITestClient(app)
    task_data = {"title": "Test Task", "description": "Test Description"}
    response1 = await client.post("/tasks/", json=task_data)
    assert response1.status_code == 201
    task_id = response1.json()["id"]
    response = await client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json() == task_data

@pytest.mark.asyncio
async def test_update_task():
    client = APITestClient(app)
    task_data = {"title": "Test Task", "description": "Test Description"}
    response1 = await client.post("/tasks/", json=task_data)
    assert response1.status_code == 201
    task_id = response1.json()["id"]
    updated_task_data = {"title": "Updated Task", "description": "Updated Description"}
    response = await client.put(f"/tasks/{task_id}", json=updated_task_data)
    assert response.status_code == 200
    assert response.json() == updated_task_data

@pytest.mark.asyncio
async def test_delete_task():
    client = APITestClient(app)
    task_data = {"title": "Test Task", "description": "Test Description"}
    response1 = await client.post("/tasks/", json=task_data)
    assert response1.status_code == 201
    task_id = response1.json()["id"]
    response = await client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    response = await client.get(f"/tasks/{task_id}")
    assert response.status_code == 404