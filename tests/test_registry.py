import pytest
from reports.registry import get_report
from reports.clickbait import ClickbaitReport


def test_get_report_clickbait():
    """Проверяем, что по имени 'clickbait' возвращается экземпляр ClickbaitReport."""
    report = get_report('clickbait')
    assert isinstance(report, ClickbaitReport)


def test_get_report_unknown():
    """Проверяем, что при неизвестном имени выбрасывается ValueError с подсказкой."""
    with pytest.raises(ValueError) as exc_info:
        get_report('unknown_report')
    assert 'Неизвестный отчёт' in str(exc_info.value)
    assert 'clickbait' in str(exc_info.value)  # подсказка с доступными отчётами