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

    # Создание экземпляра класса для работы с API
    hh_api = HeadHunterAPI()

    # Получение вакансий с hh.ru в формате JSON
    vacancies_data = hh_api.get_vacancies(search_query)

    # Преобразование набора данных из JSON в список объектов
    vacancies_list = Vacancy.cast_to_object_list(vacancies_data)

    # Фильтруем вакансии по ключевым словам в описании
    filtered_vacancies = filter_vacancies(vacancies_list, filter_words)

    # Получаем вакансии по указанной зарплате
    ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, get_salary)

    # Сортируем вакансии по зарплате
    sorted_vacancies = sort_vacancies(ranged_vacancies)

    # Получаем топ N вакансий
    top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

    # Выводим результат
    print_vacancies(top_vacancies)

    # Создаем экземпляр класса для работы с файлами
    json_saver = JSONSaver()

    # Сохраняем вакансии в файл
    for vacancy in top_vacancies:
        json_saver.add_vacancy_file(vacancy)


if __name__ == "__main__":
    user_interaction()
