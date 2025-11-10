from src.api.hh_api import HeadHunterAPI
from src.jsonsaver import JSONSaver
from src.utils import filter_vacancies, get_vacancies_by_salary, sort_vacancies, get_top_vacancies, print_vacancies
from src.vacancy import Vacancy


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

if __name__ == "__main__":
    user_interaction()
