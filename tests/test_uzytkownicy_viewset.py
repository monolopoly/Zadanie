import pytest
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from zadania.models import Task


@pytest.fixture
def users(db):
    user1 = User.objects.create_user(username="user1", password="pass123")
    user2 = User.objects.create_user(username="user2", password="pass123")
    return user1, user2


@pytest.fixture
def tasks(db, users):
    user1, user2 = users
    task1 = Task.objects.create(name="Zadanie 1", description="Opis 1", assigned_to=user1)
    task2 = Task.objects.create(name="Zadanie 2", description="Opis 2", assigned_to=user2)
    task3 = Task.objects.create(name="Zadanie 3", description="Opis 3", assigned_to=user1)
    return task1, task2, task3

@pytest.fixture
def auth_client(users):
    user1, _ = users
    client = APIClient()
    client.force_authenticate(user=user1)
    return client

@pytest.mark.django_db
def test_zadania_viewset_list(auth_client, tasks):
    response = auth_client.get("/zadanie/tasks/")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    assert any(task["name"] == "Zadanie 1" for task in data)
    assert any(task["name"] == "Zadanie 2" for task in data)
    assert any(task["name"] == "Zadanie 3" for task in data)

@pytest.mark.django_db
def test_zadania_viewset_create(auth_client):
    payload = {
        "name": "Nowe zadanie",
        "description": "Opis nowego zadania"
    }
    response = auth_client.post("/zadanie/tasks/", payload, format='json')
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["description"] == payload["description"]
    assert "id" in data


@pytest.mark.django_db
def test_zadania_viewset_retrieve(auth_client, tasks):
    task = tasks[0]
    url = f"/zadanie/tasks/{task.id}/"

    response = auth_client.get(url)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task.id
    assert data["name"] == task.name
    assert data["description"] == task.description
    assert data["assigned_to"] == task.assigned_to.id


@pytest.mark.django_db
def test_zadania_viewset_delete(auth_client, tasks):
    task_to_delete = tasks[0]
    url = f"/zadanie/tasks/{task_to_delete.id}/"

    response = auth_client.delete(url)

    assert response.status_code == 204
    assert not Task.objects.filter(id=task_to_delete.id).exists()