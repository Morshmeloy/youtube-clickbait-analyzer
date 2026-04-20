import csv
import os
from typing import List, Dict, Any


def _read_csv_file(path: str) -> List[Dict[str, Any]]:
    """Читает один CSV-файл и возвращает список словарей с преобразованными числами."""
    videos = []
    with open(path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['ctr'] = float(row['ctr'])
            row['retention_rate'] = float(row['retention_rate'])
            videos.append(row)
    return videos


def read_videos_from_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """
    Читает CSV-файлы с данными о видео и объединяет их в один список словарей.

    Ожидаемые колонки: title, ctr, retention_rate, views, likes, avg_watch_time.
    ctr и retention_rate преобразуются в float.

    :param file_paths: список путей к CSV-файлам
    :return: список словарей, каждый словарь соответствует одному видео
    :raises FileNotFoundError: если хотя бы один файл не найден
    """
    all_videos = []
    for path in file_paths:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Файл не найден: {path}")
        all_videos.extend(_read_csv_file(path))
    return all_videos
