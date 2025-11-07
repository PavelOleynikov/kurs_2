from src import vacancy
from src.jsonsaver import JSONSaver
from src.vacancy import Vacancy
from src.api.hh_api import HeadHunterAPI


# Создание экземпляра класса для работы с API сайта HeadHunter
hh_api = HeadHunterAPI()

# Получение вакансий с hh.ru в формате JSON
hh_vacancies = hh_api.get_vacancies("Python", 5)

# Преобразование набора данных из JSON в список объектов
vacancies_list = Vacancy.cast_to_object_list(hh_vacancies)

# Сохранение информации о вакансиях в файл
json_saver = JSONSaver()
json_saver.add_vacancy_file(vacancy)
json_saver.delete_vacancy_file(vacancy)
