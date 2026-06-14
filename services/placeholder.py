from services.base_service import BaseService


class PlaceholderService(BaseService):
    """Сервис для работы с JSONPlaceholder API"""

    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"

    def get_posts(self, post_id=None, params=None):
        """Получение списка постов или одного конкретного поста по ID"""
        if post_id:
            url = f'{self.base_url}/posts/{post_id}'
        else:
            url = f'{self.base_url}/posts'
        return self.get(url, params=params)

    def get_comments_by_post(self, post_id):
        """Получение комментария к посту"""
        url = f'{self.base_url}/posts/{post_id}/comments'
        return self.get(url)

    def get_users(self):
        """Получение списка пользователей"""
        url = f'{self.base_url}/users'
        return self.get(url)

    def create_post(self, title, body, user_id):
        """Создание нового поста"""
        url = f'{self.base_url}/posts'
        data = {'title': title, 'body': body, 'userId': user_id}
        return self.post(url, body=data)

    def update_post(self, post_id, title, body, user_id):
        """Полное обновление поста"""
        url = f'{self.base_url}/posts/{post_id}'
        data = {'id': post_id, 'title': title, 'body': body, 'userId': user_id}
        return self.put(url, body=data)

    def delete_post(self, post_id):
        """Удаление поста"""
        url = f'{self.base_url}/posts/{post_id}'
        return self.delete(url)
