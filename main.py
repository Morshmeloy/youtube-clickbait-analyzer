import argparse
import sys

from file_reader import read_videos_from_files
from reports.registry import get_report
from output_formatter import print_table


def parse_arguments() -> argparse.Namespace:
    """Настраивает и разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description='Анализ кликбейтности YouTube-канала. Формирует отчёт по CSV-файлам.'
    )
    parser.add_argument(
        '--files',
        nargs='+',          # '+' означает один или больше файлов
        required=True,
        help='Пути к CSV-файлам с данными (можно несколько через пробел)'
    )
    parser.add_argument(
        '--report',
        required=True,
        help='Название отчёта (например, clickbait)'
    )
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    # 1. Получаем нужный отчёт
    try:
        report = get_report(args.report)
    except ValueError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)

    # 2. Читаем данные из всех файлов
    try:
        videos = read_videos_from_files(args.files)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)

    # 3. Генерируем отчёт (фильтрация + сортировка)
    result = report.generate(videos)

    # 4. Выводим результат
    if not result:
        print("No clickbait videos found.")
    else:
        columns = ['title', 'ctr', 'retention_rate']
        print_table(result, columns)


if __name__ == '__main__':
    main()
    