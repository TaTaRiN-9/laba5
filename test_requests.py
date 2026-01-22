import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"
class TestAPI:
    def test_get_user(self):
        response = requests.get(f"{BASE_URL}/users/1")
        assert response.status_code == 200
        json_data = response.json()
        assert "id" in json_data
        assert "name" in json_data
        assert "email" in json_data
        assert "address" in json_data
        assert json_data["id"] == 1
        assert json_data["name"] == "Leanne Graham"
        assert json_data["email"] == "Sincere@april.biz"
        print("GET тест пройден")
        
    def test_post_user(self):
        data = {
        "name": "Test Testing",
        "email": "test@test.com"
        }
        response = requests.post(f"{BASE_URL}/users", json=data)
        assert response.status_code == 201
        json_data = response.json()
        assert "id" in json_data
        assert "name" in json_data
        assert "email" in json_data
        assert json_data["name"] == "Test Testing"
        assert json_data["email"] == "test@test.com"
        assert isinstance(json_data["id"], int)
        print("POST тест пройден")
        
    def test_put_user(self):
        data = {
        "name": "Updated User",
        "email": "updated@test2.com"
        }
        response = requests.put(f"{BASE_URL}/users/1", json=data)
        assert response.status_code == 200
        json_data = response.json()
        assert "id" in json_data
        assert "name" in json_data
        assert "email" in json_data
        assert json_data["name"] == "Updated User"
        assert json_data["email"] == "updated@test2.com"
        assert json_data["id"] == 1
        print("PUT тест пройден")
        
        
if __name__ == "__main__":
    test = TestAPI()
    test.test_get_user()
    test.test_post_user()
    test.test_put_user()
    print("Все автотесты прошли успешно!")