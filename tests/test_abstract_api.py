from abc import ABC

from src.api.abstract_api import HeadHunterAPI


def test_implements_HeadHunterAPI():
    """тест, что класс HeadHunterAPI наследуется от класса ABC"""

    assert issubclass(HeadHunterAPI, ABC)
