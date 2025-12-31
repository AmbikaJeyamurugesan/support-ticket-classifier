import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.fixture
def auth_client():
    user = User.objects.create_user(username="user", password="pass")
    client = APIClient()
    client.force_authenticate(user=user)
    return client
