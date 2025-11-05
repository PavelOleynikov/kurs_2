from pprint import pprint

import requests

from src.api.abstract_api import AbstractAPI


class HeadHunterAPI(AbstractAPI):
    """Класс для работы с API hh.ru"""

    def __init__(self):
        self.__base_url = "https://api.hh.ru/vacancies"

    def _connect_to_api(self) -> bool:
        """приватный метод подключения к API HeadHunter"""

        response = requests.get(self.__base_url)

        if response.status_code == 200:
            return True
        else:
            raise Exception(f"API error: {response.status_code}")

    def get_vacancies(self, search: str, per_page: int = 100) -> list[dict]:
        """
        метод получения вакансий по строке поиска
        param: search - строка поиска
        param: per_page - количество вакансий на странице
        """

        if not self._connect_to_api():
            return []

        params = {"text": search, "per_page": per_page, "area": 113, "only_with_salary": True}

        try:
            response = requests.get(self.__base_url, params=params)
            data = response.json()
            vacancies = data.get("items", [])
            return vacancies

        except ValueError as e:
            print(f"Ошибка при обработке JSON: {e}")
            return []


# if __name__ == "__main__":
#
#     hh1 = HeadHunterAPI()
#     vac = hh1.get_vacancies("Python", 100)
#
#     pprint(vac)
