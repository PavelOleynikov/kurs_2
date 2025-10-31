from abc import ABC, abstractmethod


class AbstractAPI(ABC):
    """Абстрактный класс для работы с API сайтов с вакансиями"""

    @abstractmethod
    def connect_to_api(self) -> None:
        """метод подключения к API"""

        pass

    @abstractmethod
    def get_vacancies(self, search: str) -> list[dict]:
        """метод получения вакансий по строке поиска"""

        pass
