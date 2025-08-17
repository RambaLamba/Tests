import unittest
import requests
from time import sleep


class TestYandexDiskAPI(unittest.TestCase):
    BASE_URL = 'https://cloud-api.yandex.net/v1/disk/resources'
    TOKEN = 'ВАШ ТОКЕН!'
    HEADERS = {'Authorization': f'OAuth {TOKEN}'}
    TEST_FOLDER = 'unittest_api_folder'

    @classmethod
    def setUpClass(cls):
        """Проверка доступности API перед всеми тестами"""
        if not cls.TOKEN:
            raise unittest.SkipTest("Токен не указан в переменных окружения")

        test_response = requests.get(cls.BASE_URL, headers=cls.HEADERS)
        if test_response.status_code == 401:
            raise unittest.SkipTest("Неверный токен Яндекс.Диска")
        elif test_response.status_code == 403:
            raise unittest.SkipTest("Недостаточно прав у токена")

    def setUp(self):
        """Очистка тестовой папки перед каждым тестом"""
        requests.delete(f'{self.BASE_URL}?path={self.TEST_FOLDER}',
                        headers=self.HEADERS)
        sleep(0.5)

    def test_1_folder_creation(self):
        """Тест создания папки с проверкой прав доступа"""
        response = requests.put(
            f'{self.BASE_URL}?path={self.TEST_FOLDER}',
            headers=self.HEADERS
        )

        if response.status_code == 201:
            check_response = requests.get(
                f'{self.BASE_URL}?path={self.TEST_FOLDER}',
                headers=self.HEADERS
            )
            self.assertEqual(check_response.status_code, 200)
        elif response.status_code == 403:
            self.skipTest("Недостаточно прав для создания папки")
        else:
            self.fail(f"Неожиданный код ответа: {response.status_code}")

    def test_2_existing_folder(self):
        """Тест попытки создания существующей папки"""
        requests.put(
            f'{self.BASE_URL}?path={self.TEST_FOLDER}',
            headers=self.HEADERS
        )

        response = requests.put(
            f'{self.BASE_URL}?path={self.TEST_FOLDER}',
            headers=self.HEADERS
        )

        self.assertIn(response.status_code, [403, 409],
                      f"Ожидался код 403 или 409, получен {response.status_code}")

    def test_3_invalid_token(self):
        """Тест с неверным токеном"""
        response = requests.put(
            f'{self.BASE_URL}?path={self.TEST_FOLDER}',
            headers={'Authorization': 'OAuth invalid_token'}
        )
        self.assertEqual(response.status_code, 401)


if __name__ == '__main__':
    unittest.main()