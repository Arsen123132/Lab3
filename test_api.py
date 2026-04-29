import pytest
import requests

# Використовуємо повністю відкритий тестовий API
BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users_list_status_and_structure():
    """Сценарій 1: Отримання списку користувачів (GET запит)"""
    response = requests.get(f"{BASE_URL}/users")
    
    # Перевірка статусу
    assert response.status_code == 200, f"Очікувався статус 200, отримано {response.status_code}"
    
    # Перевірка структури
    data = response.json()
    assert isinstance(data, list), "Відповідь має бути списком"
    assert len(data) > 0, "Список користувачів порожній"
    assert "name" in data[0], "У користувача відсутнє обов'язкове поле 'name'"
    assert "email" in data[0], "У користувача відсутнє обов'язкове поле 'email'"

def test_create_new_post():
    """Сценарій 2: Створення нового запису (POST запит)"""
    payload = {
        "title": "Тестовий заголовок",
        "body": "Текст для перевірки API",
        "userId": 1
    }
    
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    
    # Перевірка статусу успішного створення
    assert response.status_code == 201, f"Очікувався статус 201, отримано {response.status_code}"
    
    # Перевірка, що сервер повернув наші дані
    data = response.json()
    assert data["title"] == payload["title"], "Заголовок не збігається"
    assert "id" in data, "Сервер не згенерував ID для нового запису"

def test_resource_not_found():
    """Сценарій 3: Перевірка неіснуючого ресурсу (Негативний тест)"""
    # Звертаємося до користувача з явно неіснуючим ID
    response = requests.get(f"{BASE_URL}/users/999999")
    
    # Перевірка коректної обробки помилки
    assert response.status_code == 404, f"Очікувався статус 404, отримано {response.status_code}"