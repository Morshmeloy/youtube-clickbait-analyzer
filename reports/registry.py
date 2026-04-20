import importlib
import pkgutil
from pathlib import Path
from typing import Type, Dict
from .base import Report


def _discover_reports() -> Dict[str, Type[Report]]:
    """Динамически находит все классы-наследники Report в текущем пакете."""
    reports = {}
    package_dir = Path(__file__).parent

    for module_info in pkgutil.iter_modules([str(package_dir)]):
        module_name = module_info.name
        if module_name in ('base', 'registry'):
            continue

        module = importlib.import_module(f'.{module_name}', package=__package__)

        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if (isinstance(attr, type) and
                issubclass(attr, Report) and
                attr is not Report):

                # Определяем имя отчёта: сначала из атрибута класса, иначе — имя модуля
                report_name = getattr(attr, 'report_name', module_name)
                reports[report_name] = attr

    return reports


REPORTS: Dict[str, Type[Report]] = _discover_reports()


def get_report(name: str) -> Report:
    """Возвращает экземпляр отчёта по его имени."""
    report_class = REPORTS.get(name)
    if report_class is None:
        available = ', '.join(REPORTS.keys())
        raise ValueError(f"Неизвестный отчёт: '{name}'. Доступные: {available}")
    return report_class()
