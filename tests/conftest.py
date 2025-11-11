import json
from typing import Any, Generator
from unittest.mock import mock_open, patch

import pytest

from src.jsonsaver import JSONSaver
from src.vacancy import Vacancy


@pytest.fixture
def mock_vacancies_data() -> dict:
    """Фикстура с тестовыми данными вакансий"""
    return {
        "items": [
            {
                "id": "1",
                "name": "Python Developer",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "employer": {"name": "Test Company"},
                "snippet": {"requirement": "Python, Django", "responsibility": "Разработка"},
            },
            {
                "id": "2",
                "name": "Data Scientist",
                "salary": {"from": 120000, "to": 180000, "currency": "RUR"},
                "employer": {"name": "Data Corp"},
                "snippet": {"requirement": "Python, ML", "responsibility": "Анализ данных"},
            },
        ]
    }


@pytest.fixture
def vacancy_1() -> Vacancy:
    """фикстура 1-й вакансии"""
    return Vacancy(
        "Python Developer",
        "https://api.hh.ru/vacancies/127358012?host=hh.ru",
        200000,
        "Разработка и поддержка микросервисов на Python (FastAPI, Django)",
    )


@pytest.fixture
def vacancy_2() -> Vacancy:
    """фикстура 2-й вакансии"""
    return Vacancy(
        "Junior Python Backend Developer",
        "https://api.hh.ru/vacancies/127349797?host=hh.ru",
        100000,
        "Поддерживать и дополнять функционал CRM",
    )


@pytest.fixture
def vacancy_3() -> Vacancy:
    """фикстура 3-й вакансии"""
    return Vacancy(
        "Младший разработчик",
        "https://api.hh.ru/vacancies/127314362?host=hh.ru",
        0,
        "Проектирование программного кода согласно написанному ТЗ",
    )


@pytest.fixture
def vacancy_4() -> Vacancy:
    """фикстура 4-й вакансии"""
    return Vacancy(
        "разработчик junior",
        "https://api.hh.ru/vacancies/127314253?host=hh.ru",
        0,
        "Проектирование программного кода согласно написанному ТЗ",
    )


@pytest.fixture
def vacancies_data() -> dict:
    """Фикстура с тестовыми данными вакансий"""
    return {
        "items": [
            {
                "name": "Python Developer",
                "alternate_url": "https://api.hh.ru/vacancies/127314362?host=hh.ru",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"requirement": "Python, Django", "responsibility": "Разработка"},
            },
            {
                "name": "Data Scientist",
                "alternate_url": "https://api.hh.ru/vacancies/127349797?host=hh.ru",
                "salary": {"from": 120000, "to": 180000, "currency": "RUR"},
                "snippet": {"requirement": "Python, ML", "responsibility": "Анализ данных"},
            },
        ]
    }


@pytest.fixture
def json_saver() -> Generator[JSONSaver, Any, None]:
    """Фикстура для создания экземпляра JSONSaver."""

    with patch("builtins.open", mock_open(read_data=json.dumps({"items": []}))):
        saver = JSONSaver()
        yield saver


@pytest.fixture
def vacancies() -> list[Vacancy]:
    return [
        Vacancy("Junior Developer", "https://example.com/vacancy1", 50000, "разработка"),
        Vacancy("Senior Developer", "https://example.com/vacancy2", 100000, "разработка"),
        Vacancy("Middle Developer", "https://example.com/vacancy3", 75000, "разработка"),
        Vacancy("Data Scientist", "https://example.com/vacancy4", 100000, "тестирование"),
        Vacancy("DevOps Engineer", "https://example.com/vacancy5", 90000, "тестирование"),
    ]
