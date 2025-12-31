import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_ticket_creation():
    user = User.objects.create_user(username="test", password="pass")
    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post("/api/tickets/", {
        "title": "Payment issue",
        "description": "Money deducted but order failed"
    })

    assert response.status_code == 201
    assert response.data["category"] == "Billing"

@pytest.mark.django_db
def test_ml_prediction(auth_client):
    response = auth_client.post("/api/tickets/", {
        "title": "Refund",
        "description": "Refund not received"
    })
    assert response.data["category"] == "Billing"
