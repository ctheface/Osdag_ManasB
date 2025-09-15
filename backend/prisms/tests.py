import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from .models import Prism

# Mark all tests in this module as Django DB tests
pytestmark = pytest.mark.django_db


@pytest.fixture
def api_client():
    """A fixture to provide an API client instance."""
    return APIClient()


def test_prism_model_creation():
    """Test that a Prism instance can be created."""
    prism = Prism.objects.create(shape="rectangular", length=10, width=5, height=2)
    assert prism.pk is not None
    assert prism.shape == "rectangular"
    assert str(prism) == "rectangular #1"


def test_list_prisms_endpoint(api_client):
    """Test that the list endpoint returns a list of prisms."""
    Prism.objects.create(shape="rectangular", name="Test Prism 1", length=1, width=1, height=1)
    Prism.objects.create(shape="cylinder", name="Test Prism 2", radius=1, height=1)

    url = reverse("prism-list")
    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 2


def test_create_prism_endpoint(api_client):
    """Test that a new prism can be created via the API."""
    url = reverse("prism-list")
    data = {"shape": "rectangular", "name": "New Prism", "length": 5, "width": 5, "height": 5}
    response = api_client.post(url, data, format="json")

    assert response.status_code == status.HTTP_201_CREATED
    assert Prism.objects.count() == 1
    assert Prism.objects.get().name == "New Prism"


def test_compute_on_the_fly_endpoint(api_client):
    """Test the on-the-fly computation endpoint."""
    url = reverse("compute_on_the_fly")
    params = {"shape": "rectangular", "length": 2, "width": 3, "height": 4}
    response = api_client.get(url, params)

    assert response.status_code == status.HTTP_200_OK
    assert response.data["volume"] == 24
    assert response.data["surface_area"] == 52

