import pytest
import requests


def test_url_status(url, expected_status):
    try:
        response = requests.get(url)
        actual_status = response.status_code
    except requests.exceptions.RequestException as e:
        pytest.fail(f'Ошибка при запросе к {url}: {e}')

    assert actual_status == expected_status, (f'Для URL {url} ожидался статус {expected_status}, '
                                              f'получен {actual_status}')
