from abc import ABC, abstractmethod
from typing import List, Dict, Any


class Report(ABC):
    """
    Абстрактный базовый класс для всех отчётов.
    Каждый новый отчёт должен наследоваться от него и реализовывать метод generate.
    """

    @abstractmethod
    def generate(self, videos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Принимает список видео и возвращает обработанный список для вывода в отчёт.

        :param videos: список словарей с данными видео
        :return: отфильтрованный и отсортированный список
        """
        pass
