import requests
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseService:
    """
    Базовый класс для всех API сервисов.
    Описывает выполнение основных запросов.
    """

    def get(self, url, params=None):
        try:
            response = requests.get(url, params=params)
            logger.info(f'GET {url} -> Status: {response.status_code}')
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f'GET request failed: {e}')
            raise

    def post(self, url, body):
        try:
            headers = {'Content-Type': 'application/json'}
            response = requests.post(url, data=json.dumps(body), headers=headers)
            logger.info(f'POST {url} -> Status: {response.status_code}')
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f'POST request failed: {e}')
            raise

    def put(self, url, body):
        try:
            headers = {'Content-Type': 'application/json'}
            response = requests.put(url, data=json.dumps(body), headers=headers)
            logger.info(f'PUT {url} -> Status: {response.status_code}')
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f'PUT request failed: {e}')
            raise

    def delete(self, url):
        try:
            response = requests.delete(url)
            logger.info(f'DELETE {url} -> Status: {response.status_code}')
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f'DELETE request failed: {e}')
            raise
