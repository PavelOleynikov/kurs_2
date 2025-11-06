from abc import ABC, abstractmethod

from config import PATH_TO_JSON


class AbstractJSON(ABC):
    """Абстрактный класс для работы с json-файлами"""

    def __init__(self, filename=None):
        if filename is None:
            filename = PATH_TO_JSON
        self.__filename = filename

    @abstractmethod
    def add_vacancy_file(self, vacancy):
        """Добавление вакансий в json-файл"""

        pass

    @abstractmethod
    def get_vacancy_file(self, **criteria):
        """Получение вакансий из json-файла по критериям"""

        pass

    @abstractmethod
    def delete_vacancy(self, vacancy_id):
        """Удаление вакансии из json-файла"""

        pass
