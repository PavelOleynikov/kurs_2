import json
from typing import Any

from config import PATH_TO_JSON
from src.abstract_json import AbstractJSON
from src.vacancy import Vacancy


class JSONSaver(AbstractJSON):
    """Класс для работы с JSON-файлами"""

    def __init__(self, filename=None):

        if filename is None:
            self.__filename = PATH_TO_JSON
        else:
            self.__filename = filename

        super().__init__(self.__filename)  # передает имя файла в родительский конструктор
        self.vacancies = []
        self._load_vacancies()

    def _load_vacancies(self) -> None:
        """Читает вакансии из файла"""
        try:
            with open(self.__filename, "r", encoding="utf-8") as file:
                data = json.load(file)

                if isinstance(data, dict) and "items" in data:
                    self.vacancies = data["items"]
                elif isinstance(data, list):
                    self.vacancies = data
                else:
                    self.vacancies = []

        except FileNotFoundError:
            print("Файл не найден")
            self.vacancies = []
        except json.JSONDecodeError:
            print("Ошибка чтения файла JSON.")
            self.vacancies = []

    def _save_vacancies(self) -> None:
        """Сохраняет вакансии в файл."""

        with open(self.__filename, "w", encoding="utf-8") as file:
            # форматирование с отступами (indent), поддержка кириллицы (ensure_ascii)
            json.dump(self.vacancies, file, indent=4, ensure_ascii=False)

    def add_vacancy_file(self, vacancy: Any) -> None | dict | str:
        """Добавление вакансий в файл"""

        if isinstance(vacancy, Vacancy):
            vacancy_dict = vacancy.from_to_dict()

            for vac in self.vacancies:
                if vac.get("alternate_url") == vacancy_dict.get("alternate_url"):
                    return "Дубликат вакансии не добавлен"

            # добавляем вакансии в список
            self.vacancies.append(vacancy_dict)

            # сохраняем вакансии в файл
            self._save_vacancies()

            return vacancy_dict

        else:
            return "объект не является экземпляром класса Vacancy"

    def get_vacancy_file(self, **criteria: Any) -> list:
        """Получение вакансий из файла по критериям"""

        if criteria:
            filtered_vacancies = []
            for vacancy in self.vacancies:
                for key, value in criteria.items():
                    if vacancy.get(key) == value:
                        filtered_vacancies.append(vacancy)
            return filtered_vacancies
        return self.vacancies

    def delete_vacancy_file(self, vacancy_alternate_url: Any) -> str:
        """Удаление вакансии из файла по alternate_url"""

        count = len(self.vacancies)
        self.vacancies = [vac for vac in self.vacancies if vac.get("alternate_url") != vacancy_alternate_url]
        self._save_vacancies()

        if len(self.vacancies) < count:
            return "Вакансия успешно удалена."
        else:
            return "Вакансия с указанным alternate_url не найдена."
