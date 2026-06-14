import pytest
from services.placeholder import PlaceholderService


@pytest.fixture()
def placeholder_api():
    return PlaceholderService()


def test_get_all_posts(placeholder_api):
    response = placeholder_api.get_posts()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 100


def test_get_post_by_id(placeholder_api):
    response = placeholder_api.get_posts(post_id=1)
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == 1
    assert 'title' in data


@pytest.mark.parametrize('user_id', [1, 2, 3])
def test_get_posts_by_user(placeholder_api, user_id):
    params = {'userId': user_id}
    response = placeholder_api.get_posts(params=params)
    assert response.status_code == 200
    data = response.json()
    for post in data:
        assert post['userId'] == user_id


@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_get_post_by_id_parametrized(placeholder_api, post_id):
    response = placeholder_api.get_posts(post_id=post_id)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == post_id


def test_create_post(placeholder_api):
    response = placeholder_api.create_post(
        title='Test title',
        body='Test body',
        user_id=1
    )
    assert response.status_code == 201
    data = response.json()
    assert data['title'] == 'Test title'
    assert data['body'] == 'Test body'
    assert data['userId'] == 1


def test_delete_post(placeholder_api):
    response = placeholder_api.delete_post(post_id=1)
    assert response.status_code == 200
