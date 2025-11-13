from abc import ABC, abstractmethod

from config import PATH_TO_JSON


class AbstractJSON(ABC):
    """Абстрактный класс для работы с файлами"""

    def __init__(self, filename=None):
        if filename is None:
            filename = PATH_TO_JSON
        self.__filename = filename

    @abstractmethod
    def add_vacancy_file(self, vacancy):
        """Добавление вакансий в файл"""

        pass

    @abstractmethod
    def get_vacancy_file(self, **criteria):
        """Получение вакансий из файла по критериям"""

        pass

    @abstractmethod
    def delete_vacancy_file(self, vacancy_url):
        """Удаление вакансии из файла"""

        pass
