import pytest

from src.utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
from src.vacancy import Vacancy


def test_filter_vacancies(vacancies: list[Vacancy]) -> None:
    """Тест фильтрации вакансий по ключевым словам в описании"""

    filtered = filter_vacancies(vacancies, "разработка")
    assert len(filtered) == 3
    assert filtered == [
        Vacancy("Junior Developer", "https://example.com/vacancy1", 50000, "разработка"),
        Vacancy("Senior Developer", "https://example.com/vacancy2", 100000, "разработка"),
        Vacancy("Middle Developer", "https://example.com/vacancy3", 75000, "разработка"),
    ]

    filtered = filter_vacancies(vacancies, [])
    assert len(filtered) == len(vacancies)


def test_get_vacancies_by_salary(vacancies: list[Vacancy]) -> None:
    """Тест получения вакансий по зарплате"""

    filtered = get_vacancies_by_salary(vacancies, 90000)
    assert len(filtered) == 3

    filtered = get_vacancies_by_salary(vacancies)
    assert len(filtered) == len(vacancies)

    with pytest.raises(ValueError) as e:
        get_vacancies_by_salary(vacancies, "abc")
    assert "Не удалось преобразовать значение зарплаты, оно должно быть числовым." in str(e.value)


def test_sort_vacancies(vacancies: list[Vacancy]) -> None:
    """Тест сортировки вакансий по зарплате"""

    sorted_vacancies = sort_vacancies(vacancies)
    assert sorted_vacancies == [
        Vacancy("Senior Developer", "https://example.com/vacancy2", 100000, "разработка"),
        Vacancy("Data Scientist", "https://example.com/vacancy4", 100000, "тестирование"),
        Vacancy("DevOps Engineer", "https://example.com/vacancy5", 90000, "тестирование"),
        Vacancy("Middle Developer", "https://example.com/vacancy3", 75000, "разработка"),
        Vacancy("Junior Developer", "https://example.com/vacancy1", 50000, "разработка"),
    ]


def test_get_top_vacancies(vacancies: list[Vacancy]) -> None:
    """Тест получения топ-вакансий"""

    filtered = get_top_vacancies(vacancies, 3)
    assert len(filtered) == 3
    assert filtered == [
        Vacancy("Junior Developer", "https://example.com/vacancy1", 50000, "разработка"),
        Vacancy("Senior Developer", "https://example.com/vacancy2", 100000, "разработка"),
        Vacancy("Middle Developer", "https://example.com/vacancy3", 75000, "разработка"),
    ]


def test_print_vacancies(capsys, vacancies: list[Vacancy]) -> None:
    """Тест вывода вакансий"""

    print_vacancies(vacancies)
    captured = capsys.readouterr().out
    expected = (
        "1. Название вакансии: Junior Developer, Ссылка: https://example.com/vacancy1, "
        "Зарплата: 50000, Описание: разработка\n"
        "2. Название вакансии: Senior Developer, Ссылка: https://example.com/vacancy2,"
        " Зарплата: 100000, Описание: разработка\n"
        "3. Название вакансии: Middle Developer, Ссылка: https://example.com/vacancy3,"
        " Зарплата: 75000, Описание: разработка\n"
        "4. Название вакансии: Data Scientist, Ссылка: https://example.com/vacancy4,"
        " Зарплата: 100000, Описание: тестирование\n"
        "5. Название вакансии: DevOps Engineer, Ссылка: https://example.com/vacancy5,"
        " Зарплата: 90000, Описание: тестирование\n"
    )

    assert captured == expected
