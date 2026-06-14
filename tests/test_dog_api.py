import pytest
from services.dog_service import DogService


@pytest.fixture()
def dog_api():
    return DogService()


def test_get_random_image(dog_api):
    response = dog_api.get_random_image()
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'success'
    assert 'message' in data
    assert data['message'].startswith('https://images.dog.ceo/')


def test_get_all_breeds(dog_api):
    response = dog_api.get_all_breeds()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data['message'], dict)
    assert len(data['message']) > 0


@pytest.mark.parametrize('breed', ['hound', 'beagle', 'bulldog'])
def test_get_random_image_by_breed(dog_api, breed):
    response = dog_api.get_random_image_by_breed(breed)
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'success'
    assert breed.lower() in data['message'].lower()


@pytest.mark.parametrize('breed', ['hound', 'beagle'])
def test_get_all_images_by_breed(dog_api, breed):
    response = dog_api.get_all_images_by_breed(breed)
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'success'
    assert isinstance(data['message'], list)
    assert len(data['message']) > 0


def test_get_sub_breeds(dog_api):
    response = dog_api.get_sub_breeds('hound')
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'success'
    assert isinstance(data['message'], list)
    assert len(data['message']) > 0
