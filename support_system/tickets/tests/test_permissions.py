import pytest
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_auth_required():
    client = APIClient()
    response = client.get("/api/tickets/")
    assert response.status_code == 401
