import pytest
import csv
from pathlib import Path


@pytest.fixture
def sample_csv_file(tmp_path):
    """Создаёт временный CSV-файл с тестовыми данными."""
    data = [
        ['title', 'ctr', 'retention_rate', 'views', 'likes', 'avg_watch_time'],
        ['Video A', '20.5', '30.0', '1000', '50', '5.0'],
        ['Video B', '10.0', '50.0', '2000', '100', '7.0'],   # не кликбейт (низкий ctr)
        ['Video C', '18.0', '35.0', '1500', '80', '6.0'],    # кликбейт
        ['Video D', '25.0', '20.0', '3000', '200', '3.0'],   # кликбейт
        ['Video E', '16.0', '45.0', '1200', '60', '8.0'],    # не кликбейт (высокое удержание)
    ]
    file_path = tmp_path / 'test_stats.csv'
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)
    return str(file_path)


@pytest.fixture
def expected_videos():
    """Возвращает ожидаемый список словарей после чтения файла."""
    return [
        {'title': 'Video A', 'ctr': 20.5, 'retention_rate': 30.0, 'views': '1000', 'likes': '50', 'avg_watch_time': '5.0'},
        {'title': 'Video B', 'ctr': 10.0, 'retention_rate': 50.0, 'views': '2000', 'likes': '100', 'avg_watch_time': '7.0'},
        {'title': 'Video C', 'ctr': 18.0, 'retention_rate': 35.0, 'views': '1500', 'likes': '80', 'avg_watch_time': '6.0'},
        {'title': 'Video D', 'ctr': 25.0, 'retention_rate': 20.0, 'views': '3000', 'likes': '200', 'avg_watch_time': '3.0'},
        {'title': 'Video E', 'ctr': 16.0, 'retention_rate': 45.0, 'views': '1200', 'likes': '60', 'avg_watch_time': '8.0'},
    ]