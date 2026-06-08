# tests/test_endpoints.py
import pytest
from fastapi.testclient import TestClient

# Configure default pytest-asyncio marker behaviors across testing assertions
pytestmark = pytest.mark.asyncio


def test_system_health_check_endpoint(client: TestClient):
    """ Verifies responsive uptime health loops across standard gateway entries. """
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "Enterprise iota Portal API"}


def test_user_registration_and_login_lifecycle(client: TestClient):
    """
    Verifies that client endpoints accurately receive account payloads,
    hashes records, and issues functional authentication token dictionaries back to the client.
    """
    test_account_payload = {
        "email": "developer_test@iota.com",
        "password": "secure_password_123",
        "first_name": "Automated",
        "last_name": "Tester",
        "phone_number": "+123456789",
        "iota_name": "Test Infrastructure Inc."
    }

    # 1. Execute an Account Registration Loop
    registration_response = client.post("/api/v1/auth/register", json=test_account_payload)
    assert registration_response.status_code == 201
    registered_json = registration_response.json()
    assert registered_json["email"] == test_account_payload["email"]
    assert "id" in registered_json

    # 2. Authenticate and Fetch Token Pairs via Form Request Data Structure
    login_form_payload = {
        "username": test_account_payload["email"],
        "password": test_account_payload["password"]
    }
    login_response = client.post("/api/v1/auth/login", data=login_form_payload)
    assert login_response.status_code == 200
    token_json = login_response.json()
    assert "access_token" in token_json
    assert token_json["token_type"] == "bearer"

    # 3. Access Authenticated '/me' Session Router Context Using Bearer Token Headers
    auth_headers = {"Authorization": f"Bearer {token_json['access_token']}"}
    profile_response = client.get("/api/v1/auth/me", headers=auth_headers)
    assert profile_response.status_code == 200
    profile_json = profile_response.json()
    assert profile_json["email"] == test_account_payload["email"]
    assert profile_json["profile"]["first_name"] == "Automated"


def test_invalid_login_credentials_rejection(client: TestClient):
    """ Assures that protection handlers reject missing passwords with 401 statuses. """
    malicious_login_payload = {
        "username": "unknown_profile@iota.com",
        "password": "wrong_password_leak"
    }
    response = client.post("/api/v1/auth/login", data=malicious_login_payload)
    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect email or password configured."


def test_public_cms_open_access_channels(client: TestClient):
    """ Validates that marketing layout nodes can be queried openly without active session tokens. """
    services_response = client.get("/api/v1/cms/services")
    assert services_response.status_code == 200
    assert isinstance(services_response.json(), list)

    articles_response = client.get("/api/v1/cms/articles")
    assert articles_response.status_code == 200
    assert isinstance(articles_response.json(), list)