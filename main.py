from src.vacancy import Vacancy
from src.api.hh_api import HeadHunterAPI


# Создание экземпляра класса для работы с API сайта HeadHunter
hh_api = HeadHunterAPI()

# Получение вакансий с hh.ru в формате JSON
hh_vacancies = hh_api.get_vacancies("Python", 20)

# Преобразование набора данных из JSON в список объектов
vacancies_list = Vacancy.cast_to_object_list(hh_vacancies)
print(vacancies_list)
