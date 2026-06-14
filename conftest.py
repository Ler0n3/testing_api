import pytest


def pytest_addoption(parser):
    parser.addoption(
        '--url',
        action='store',
        default='http://ya.ru',
        help='URL для проверки (по умолчанию http://ya.ru)'
    )
    parser.addoption(
        '--status_code',
        action='store',
        default=200,
        type=int,
        help='Ожидаемый статус код (по умолчанию 200)'
    )


@pytest.fixture
def url(request):
    return request.config.getoption('--url')


@pytest.fixture
def expected_status(request):
    return request.config.getoption('--status_code')
