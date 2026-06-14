from services.base_service import BaseService


class DogService(BaseService):
    """Сервис для работы с Dog API"""

    def __init__(self):
        self.base_url = "https://dog.ceo/api"

    def get_random_image(self):
        """Получение случайного изображения собаки"""
        url = f'{self.base_url}/breeds/image/random'
        return self.get(url)

    def get_all_breeds(self):
        """Получение списка всех пород"""
        url = f'{self.base_url}/breeds/list/all'
        return self.get(url)

    def get_random_image_by_breed(self, breed):
        """Получение случайного изображения для конкретной породы"""
        url = f'{self.base_url}/breed/{breed}/images/random'
        return self.get(url)

    def get_all_images_by_breed(self, breed):
        """Получение всех изображений для конкретной породы"""
        url = f'{self.base_url}/breed/{breed}/images'
        return self.get(url)

    def get_sub_breeds(self, breed):
        """Получение списка подвидов для конкретной породы"""
        url = f'{self.base_url}/breed/{breed}/list'
        return self.get(url)
