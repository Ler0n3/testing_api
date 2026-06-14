from services.base_service import BaseService


class BreweryService(BaseService):
    """Сервис для работы с Open Brewery DB API"""

    def __init__(self):
        self.base_url = "https://api.openbrewerydb.org/v1"

    def get_breweries(self, breweries_id=None, params=None):
        """Получение списка пивоварен или одной конкретной по ID"""
        if breweries_id:
            url = f'{self.base_url}/breweries/{breweries_id}'
            return self.get(url)
        else:
            url = f'{self.base_url}/breweries'
            return self.get(url, params=params)

    def get_breweries_meta(self, params=None):
        """Получение мета-информации (количество, страницы) по фильтру"""
        url = f'{self.base_url}/breweries/meta'
        return self.get(url, params=params)

    def get_random_brewery(self):
        """Получение случайной пивоварни"""
        url = f'{self.base_url}/breweries/random'
        return self.get(url)
