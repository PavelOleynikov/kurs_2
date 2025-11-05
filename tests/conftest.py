import pytest


@pytest.fixture
def mock_vacancies_data():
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
