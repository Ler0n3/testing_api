import pytest
from services.openbrewerydb import BreweryService


@pytest.fixture()
def brewery_api():
    return BreweryService()


def test_all_breweries(brewery_api):
    response = brewery_api.get_breweries()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_brewery_by_id(brewery_api):
    response_all = brewery_api.get_breweries()
    first_id = response_all.json()[0]['id']
    response = brewery_api.get_breweries(breweries_id=first_id)
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == first_id


@pytest.mark.parametrize('country', ['united_states', 'canada'])
def test_filter_by_country(brewery_api, country):
    params = {'by_country': country}
    response = brewery_api.get_breweries(params=params)
    assert response.status_code == 200
    data = response.json()
    if len(data) > 0:
        for brewery in data:
            assert brewery['country'].lower() == country.replace("_", " ")


@pytest.mark.parametrize('per_page', [3, 5])
def test_pagination(brewery_api, per_page):
    params = {'per_page': per_page}
    response = brewery_api.get_breweries(params=params)
    assert response.status_code == 200
    data = response.json()
    assert len(data) <= per_page


def test_random_brewery(brewery_api):
    response = brewery_api.get_random_brewery()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert 'id' in data[0]
