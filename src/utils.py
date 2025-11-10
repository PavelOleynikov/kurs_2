from typing import Any

from src.api.hh_api import HeadHunterAPI
from src.jsonsaver import JSONSaver
from src.vacancy import Vacancy


def filter_vacancies(vacancies_list: Any, filter_words: Any) -> list:
    """Функция для фильтрации вакансий по ключевым словам в описании"""

    if not filter_words:
        return vacancies_list

    if isinstance(filter_words, str):
        filter_words = [filter_words]

    filtered_vacancies = []

    for vac in vacancies_list:
        if vac.responsibility is not None:
            if any(word.lower() in vac.responsibility.lower() for word in filter_words):
                filtered_vacancies.append(vac)

    return filtered_vacancies


def get_vacancies_by_salary(filtered_vacancies: Any, get_salary: Any) -> list | None:
    """Функция получения вакансий по указанной зарплате"""

    if not get_salary:
        print("Желаемый уровень зарплаты не введен.")
        return filtered_vacancies

    try:
        get_salary = float(get_salary.replace(" ", ""))  # удаляем пробелы и преобразуем в число
    except ValueError:
        raise ValueError("Не удалось преобразовать значение зарплаты, оно должно быть числовым.")

    filtered_list = [vacancy for vacancy in filtered_vacancies if vacancy.salary == get_salary]

    return filtered_list


def sort_vacancies(filtered_list: Any) -> list:
    """Функция сортировки вакансий по зарплате"""

    return sorted(filtered_list, reverse=True)


def get_top_vacancies(sorted_vacancies: Any, top_n: Any) -> Any:
    """Функция получения топ-вакансий"""

    return sorted_vacancies[:top_n]


def print_vacancies(top_vacancies: Any) -> None:
    """Функция вывода вакансий"""

    for i, vacancy in enumerate(top_vacancies, start=1):
        print(f"{i}. {vacancy}")


def user_interaction():
    """Функция взаимодействия с пользователем"""

    print("Приветствуем! Предлагаем поиск вакансий по указанной зарплате")

    search_query = input("Введите поисковый запрос: ")
    top_n = int(input("Введите количество вакансий для вывода в топ N: "))
    filter_words = input("Введите ключевые слова для фильтрации вакансий: ").split()
    get_salary = input("Введите желаемый уровень зарплаты: ")
    print("Ожидайте, формируем результат вашего запроса")

    hh_api = HeadHunterAPI()
    vacancies_data = hh_api.get_vacancies(search_query)
    vacancies_list = Vacancy.cast_to_object_list(vacancies_data)

    json_saver = JSONSaver()
    json_saver.add_vacancy_file(vacancies_list)
    json_saver.delete_vacancy_file(vacancies_list)

    filtered_vacancies = filter_vacancies(vacancies_list, filter_words)
    ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, get_salary)
    sorted_vacancies = sort_vacancies(ranged_vacancies)
    top_vacancies = get_top_vacancies(sorted_vacancies, top_n)
    print_vacancies(top_vacancies)
