import pytest
from file_reader import read_videos_from_files


def test_read_videos_from_files_success(sample_csv_file, expected_videos):
    """Проверяем, что файл читается корректно и ctr/retention_rate становятся float."""
    result = read_videos_from_files([sample_csv_file])
    assert result == expected_videos


def test_read_videos_from_files_multiple(sample_csv_file, tmp_path):
    """Проверяем, что несколько файлов объединяются."""
    # Создадим второй файл с одним видео
    second_file = tmp_path / 'second.csv'
    with open(second_file, 'w', encoding='utf-8') as f:
        f.write('title,ctr,retention_rate,views,likes,avg_watch_time\n')
        f.write('Video F,22.0,38.0,5000,300,4.0\n')

    result = read_videos_from_files([sample_csv_file, str(second_file)])
    # В первом файле 5 записей (считая заголовок), во втором 1 -> всего 6
    assert len(result) == 6
    assert result[-1]['title'] == 'Video F'
    assert result[-1]['ctr'] == 22.0
    assert result[-1]['retention_rate'] == 38.0

def test_read_videos_from_files_not_found():
    """Проверяем, что при отсутствии файла выбрасывается FileNotFoundError."""
    with pytest.raises(FileNotFoundError) as exc_info:
        read_videos_from_files(['nonexistent.csv'])
    assert 'nonexistent.csv' in str(exc_info.value)
    
def test_read_videos_from_empty_file(tmp_path):
    """Пустой CSV-файл (только заголовки) возвращает пустой список."""
    empty_file = tmp_path / 'empty.csv'
    with open(empty_file, 'w', encoding='utf-8') as f:
        f.write('title,ctr,retention_rate,views,likes,avg_watch_time\n')
    
    result = read_videos_from_files([str(empty_file)])
    assert result == []
    