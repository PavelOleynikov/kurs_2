from unittest.mock import Mock, patch

from src.api.hh_api import HeadHunterAPI


@patch("src.api.hh_api.requests.get")
def test_get_vacancies(mock_get, mock_vacancies_data: dict) -> None:
    """тест корректности подключения и ответа на запрос получения вакансии"""

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = mock_vacancies_data

    mock_get.return_value = mock_response

    hh1 = HeadHunterAPI()
    result = hh1.get_vacancies("Python", 100)

    assert mock_get.call_count == 2  # Проверяем что было два вызова requests.get
    assert len(result) == 2
    assert result[0]["name"] == "Python Developer"
    assert result[1]["name"] == "Data Scientist"
