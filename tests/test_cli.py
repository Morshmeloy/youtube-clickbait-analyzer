import subprocess
import sys
from pathlib import Path


def run_main(*args):
    """Вспомогательная функция для запуска main.py с аргументами."""
    cmd = [sys.executable, 'main.py'] + list(args)
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result


def test_cli_clickbait_success(sample_csv_file):
    """Проверяем успешный запуск с корректными данными."""
    result = run_main('--files', sample_csv_file, '--report', 'clickbait')
    assert result.returncode == 0
    # Проверяем наличие ожидаемых строк в выводе
    assert 'title' in result.stdout
    assert 'Video A' in result.stdout
    assert 'Video C' in result.stdout
    assert 'Video D' in result.stdout
    assert 'Video B' not in result.stdout
    assert 'Video E' not in result.stdout


def test_cli_file_not_found():
    """Проверяем, что при отсутствии файла выводится конкретная ошибка и код 1."""
    result = run_main('--files', 'nonexistent.csv', '--report', 'clickbait')
    assert result.returncode == 1
    # Проверяем точное сообщение об ошибке, а не просто слово "Ошибка"
    assert 'Файл не найден: nonexistent.csv' in result.stderr or \
           'Файл не найден: nonexistent.csv' in result.stdout


def test_cli_multiple_files_one_missing(sample_csv_file, tmp_path):
    """Если один из нескольких файлов отсутствует, программа должна завершиться с ошибкой."""
    missing_file = tmp_path / 'missing.csv'
    # Файл не создаём — он отсутствует
    result = run_main('--files', sample_csv_file, str(missing_file), '--report', 'clickbait')
    assert result.returncode == 1
    assert 'Файл не найден' in result.stderr or 'Файл не найден' in result.stdout


def test_cli_unknown_report(sample_csv_file):
    """Проверяем ошибку при неизвестном отчёте."""
    result = run_main('--files', sample_csv_file, '--report', 'badreport')
    assert result.returncode == 1
    assert 'Неизвестный отчёт' in result.stderr or 'Неизвестный отчёт' in result.stdout


def test_cli_no_clickbait_found(tmp_path):
    """Если нет подходящих видео, выводится сообщение."""
    csv_file = tmp_path / 'no_clickbait.csv'
    with open(csv_file, 'w', encoding='utf-8') as f:
        f.write('title,ctr,retention_rate,views,likes,avg_watch_time\n')
        f.write('Boring Video,10.0,50.0,100,10,10.0\n')

    result = run_main('--files', str(csv_file), '--report', 'clickbait')
    assert result.returncode == 0
    assert 'No clickbait videos found' in result.stdout


def test_cli_multiple_files(sample_csv_file, tmp_path):
    """Проверяем, что обрабатываются несколько файлов."""
    second_file = tmp_path / 'second.csv'
    with open(second_file, 'w', encoding='utf-8') as f:
        f.write('title,ctr,retention_rate,views,likes,avg_watch_time\n')
        f.write('Extra Clickbait,30.0,20.0,100,10,5.0\n')

    result = run_main('--files', sample_csv_file, str(second_file), '--report', 'clickbait')
    assert result.returncode == 0
    assert 'Extra Clickbait' in result.stdout
    