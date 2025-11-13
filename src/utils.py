from typing import Any


def filter_vacancies(vacancies_list: list, filter_words: str) -> list:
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


def get_vacancies_by_salary(filtered_vacancies: list, get_salary: Any | None = None) -> list | None:
    """Функция получения вакансий по указанной зарплате"""

    if get_salary is None:
        print("Желаемый уровень зарплаты не введен. Возвращаем список всех вакансий")
        return filtered_vacancies

    try:
        get_salary = float(get_salary)
    except ValueError:
        raise ValueError("Не удалось преобразовать значение зарплаты, оно должно быть числовым.")

    filtered_list = [vacancy for vacancy in filtered_vacancies if vacancy.salary <= get_salary]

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
