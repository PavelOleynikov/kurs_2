from abc import ABC

from src.api.abstract_api import AbstractAPI


def test_implements_AbstractAPI() -> None:
    """тест, что класс HeadHunterAPI наследуется от класса ABC"""

    assert issubclass(AbstractAPI, ABC)
