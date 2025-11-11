from src.vacancy import Vacancy


def test_init_vacancy(vacancy_1: Vacancy) -> None:
    """тест инициализации объекта класса Vacancy"""

    assert vacancy_1.name == "Python Developer"
    assert vacancy_1.alternate_url == "https://api.hh.ru/vacancies/127358012?host=hh.ru"
    assert vacancy_1.salary == 200000
    assert vacancy_1.responsibility == "Разработка и поддержка микросервисов на Python (FastAPI, Django)"


def test_str_vacancy(vacancy_1: Vacancy) -> None:
    """тест строчного вывода вакансии"""

    assert str(vacancy_1) == (
        "Название вакансии: Python Developer, "
        "Ссылка: https://api.hh.ru/vacancies/127358012?host=hh.ru,"
        " Зарплата: 200000,"
        " Описание: Разработка и поддержка микросервисов на Python (FastAPI, Django)"
    )


def test_from_to_dict(vacancy_1: Vacancy) -> None:
    """тест преобразования объекта класса Vacancy в словарь"""

    assert vacancy_1.from_to_dict() == {
        "name": "Python Developer",
        "alternate_url": "https://api.hh.ru/vacancies/127358012?host=hh.ru",
        "salary": 200000,
        "responsibility": "Разработка и поддержка микросервисов на Python (FastAPI, Django)",
    }


def test_cast_to_object_list(vacancies_data: dict) -> None:
    """тест преобразования набора данных из JSON в список объектов класса Vacancy"""

    vacancies = Vacancy.cast_to_object_list(vacancies_data["items"])
    # Проверяем, что возвращается список
    assert isinstance(vacancies, list)
    # Проверяем количество вакансий
    assert len(vacancies) == 2

    assert vacancies[0].name == "Python Developer"
    assert vacancies[0].alternate_url == "https://api.hh.ru/vacancies/127314362?host=hh.ru"
    assert vacancies[0].salary == 100000
    assert vacancies[0].responsibility == "Разработка"

    # Проверяем вторую вакансию
    assert vacancies[1].name == "Data Scientist"
    assert vacancies[1].alternate_url == "https://api.hh.ru/vacancies/127349797?host=hh.ru"
    assert vacancies[1].salary == 120000
    assert vacancies[1].responsibility == "Анализ данных"


def test_none_salary(vacancy_3: Vacancy) -> None:
    """тест валидации данных по зарплате(не указана)"""

    assert vacancy_3.salary == "Зарплата не указана"


def test_lt_salary(vacancy_2: Vacancy, vacancy_1: Vacancy) -> None:
    """тест сравнения зарплаты(меньше)"""

    assert vacancy_2.salary < vacancy_1.salary


def test_gt_salary(vacancy_1: Vacancy, vacancy_2: Vacancy) -> None:
    """тест сравнения зарплаты(больше)"""

    assert vacancy_1.salary > vacancy_2.salary


def test_eq_salary(vacancy_3: Vacancy, vacancy_4: Vacancy) -> None:
    """тест сравнения зарплаты(равно)"""

    assert vacancy_3.salary == vacancy_4.salary
