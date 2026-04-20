from typing import List, Dict, Any

try:
    from tabulate import tabulate
except ImportError as e:
    raise ImportError(
        "Библиотека 'tabulate' не установлена. "
        "Установите её командой: pip install tabulate"
    ) from e


def print_table(data: List[Dict[str, Any]], columns: List[str]) -> None:
    """
    Выводит данные в виде таблицы в консоль.

    :param data: список словарей с данными
    :type data: List[Dict[str, Any]]
    :param columns: список названий колонок, которые нужно отобразить (ключи словарей)
    :type columns: List[str]
    """
    if not data:
        print("Нет данных для отображения.")
        return

    table_data = []
    for row in data:
        table_row = [row.get(col, '') for col in columns]
        table_data.append(table_row)

    print(tabulate(table_data, headers=columns, tablefmt='grid'))
    