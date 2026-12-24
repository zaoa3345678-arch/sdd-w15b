"""config.py 的測試：檢查共用設定是否合理。不連網、不需要 API key。

執行：python -m pytest test_config.py -v
"""
import config


def test_number_settings_are_positive_integers():
    """字數上限與卡片張數必須是大於 0 的整數。"""
    for value in (config.MAX_INPUT_CHARS, config.CARD_COUNT):
        assert type(value) is int
        assert value > 0


def test_text_settings_are_valid():
    """標題、模型名稱、難度選項不可空白，且難度不可重複。"""
    assert isinstance(config.LEVELS, list)
    assert len(config.LEVELS) > 0
    assert len(config.LEVELS) == len(set(config.LEVELS))

    for text in [config.APP_TITLE, config.MODEL] + config.LEVELS:
        assert isinstance(text, str)
        assert text.strip() != ""