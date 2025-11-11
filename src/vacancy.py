class Vacancy:
    """Класс для работы с вакансиями"""

    __slots__ = ("name", "alternate_url", "salary", "responsibility")

    def __init__(self, name: str, alternate_url: str, salary: int | float | None, responsibility: str = None):
        self.name = name  # название вакансии
        self.alternate_url = alternate_url  # ссылка на вакансию
        self.salary = self._validate_salary(salary)  # зарплата
        self.responsibility = responsibility  # описание вакансии

    def __str__(self) -> str:
        return (
            f"Название вакансии: {self.name}, Ссылка: {self.alternate_url}, "
            f"Зарплата: {self.salary}, Описание: {self.responsibility}"
        )

    def __repr__(self) -> str:
        return self.__str__()

    def from_to_dict(self) -> dict:
        """Преобразование объекта класса Vacancy в словарь"""
        return {
            "name": self.name,
            "alternate_url": self.alternate_url,
            "salary": self.salary,
            "responsibility": self.responsibility,
        }

    @classmethod
    def cast_to_object_list(cls, hh_vacancies) -> list:
        """Преобразование набора данных из JSON в список объектов класса Vacancy"""

        vacancies_list = []
        for item in hh_vacancies:
            name = item.get("name")
            alternate_url = item.get("alternate_url")
            salary = item.get("salary", {}).get("from")
            responsibility = item.get("snippet", {}).get("responsibility")
            vacancy = cls(name, alternate_url, salary, responsibility)
            vacancies_list.append(vacancy)
        return vacancies_list

    @staticmethod
    def _validate_salary(salary: int | float | None) -> None | str | int | float:
        """метод валидации данных по зарплате"""

        if salary is None:
            return 0

        if isinstance(salary, (int, float)):
            if salary <= 0:
                return "Зарплата не указана"
            return salary

    def __lt__(self, other) -> bool:
        """Метод для операции сравнения (меньше)"""

        if isinstance(other, Vacancy):
            return self.salary < other.salary
        return NotImplemented

    def __gt__(self, other) -> bool:
        """Метод для операции сравнения (больше)"""

        if isinstance(other, Vacancy):
            return self.salary > other.salary
        return NotImplemented

    def __eq__(self, other) -> bool:
        """метод сравнения по зарплате (равно)"""

        if isinstance(other, Vacancy):
            return self.salary == other.salary
        return False
