from abc import ABC, abstractmethod


class HeadHunterAPI(ABC):
    """Абстрактный класс для работы с API сайтов с вакансиями"""

    @abstractmethod
    def connect_to_API(self, *args, **kwargs):
        """метод подключения к API"""

        pass

    @abstractmethod
    def get_vacancies(self, *args, **kwargs):
        """метод получения вакансий"""

        pass
