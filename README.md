# YouTube Clickbait Analyzer

CLI-утилита для поиска кликбейтных видео по CSV-метрикам YouTube.

## Требования

- Python 3.8+
- Зависимости из `requirements.txt`

## Установка

pip install -r requirements.txt

## Использование

python main.py --files data/stats1.csv data/stats2.csv --report clickbait

## Скриншот работы

![Запуск программы](screenshotVS.png)

Видео отобраны по условиям: CTR > 15 и удержание < 40, отсортированы по убыванию CTR.

*Добавление новых отчётов: создайте класс-наследник `Report` в пакете `reports`. Имя отчёта задаётся атрибутом класса `report_name` (по умолчанию — имя модуля).*

*Комментарии в коде написаны с использованием AI-помощника.*
