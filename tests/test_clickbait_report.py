import pytest
from reports.clickbait import ClickbaitReport


def test_clickbait_filters_and_sorts():
    """Проверяем фильтрацию и сортировку по убыванию ctr."""
    videos = [
        {'title': 'A', 'ctr': 20.0, 'retention_rate': 30.0},   # подходит
        {'title': 'B', 'ctr': 10.0, 'retention_rate': 30.0},   # не подходит (ctr низкий)
        {'title': 'C', 'ctr': 25.0, 'retention_rate': 20.0},   # подходит
        {'title': 'D', 'ctr': 18.0, 'retention_rate': 50.0},   # не подходит (retention высокий)
        {'title': 'E', 'ctr': 16.0, 'retention_rate': 39.0},   # подходит (граничное значение)
        {'title': 'F', 'ctr': 15.0, 'retention_rate': 30.0},   # не подходит (ctr == 15, а нужно > 15)
        {'title': 'G', 'ctr': 30.0, 'retention_rate': 40.0},   # не подходит (retention == 40, а нужно < 40)
    ]

    report = ClickbaitReport()
    result = report.generate(videos)

    # Должны остаться A, C, E, причём отсортированные по убыванию ctr
    assert len(result) == 3
    assert result[0]['title'] == 'C'   # ctr 25.0
    assert result[1]['title'] == 'A'   # ctr 20.0
    assert result[2]['title'] == 'E'   # ctr 16.0


def test_clickbait_empty_input():
    """Пустой список на входе даёт пустой результат."""
    report = ClickbaitReport()
    result = report.generate([])
    assert result == []


def test_clickbait_no_matches():
    """Если ни одно видео не удовлетворяет условиям, возвращается пустой список."""
    videos = [
        {'title': 'X', 'ctr': 10.0, 'retention_rate': 30.0},
        {'title': 'Y', 'ctr': 20.0, 'retention_rate': 50.0},
    ]
    report = ClickbaitReport()
    result = report.generate(videos)
    assert result == []