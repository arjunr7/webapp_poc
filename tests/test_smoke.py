import pytest
from django.conf import settings
from django.contrib.auth.models import User
from django.db import connection


def test_settings_loaded():
    assert settings.ROOT_URLCONF == "config.urls"


@pytest.mark.django_db
def test_db_connection():
    assert User.objects.count() == 0


@pytest.mark.django_db
def test_user_creation():
    User.objects.create_user(username="Arjun", password="test_pw")
    assert User.objects.filter(username="Arjun").exists()


@pytest.mark.django_db
def test_uses_postgres_as_expected_user():
    assert connection.vendor == "postgresql"
    assert connection.settings_dict["USER"] == "coffee"
