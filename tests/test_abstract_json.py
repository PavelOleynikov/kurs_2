from abc import ABC

from src.abstract_json import AbstractJSON


def test_implements_AbstractJSON() -> None:
    """тест, что класс AbstractJSON наследуется от класса ABC"""

    assert issubclass(AbstractJSON, ABC)
