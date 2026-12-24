"""組員測試範例：用假的 AI 測試 service.make_cards。不連網、不需要 API key。

每位組員可複製成自己的檔案（例如 test_member_amy.py），再改成自己負責的測試。
執行：python -m pytest test_member_example.py -v
"""
from ai_client import make_fake_ask
from config import LEVELS
from service import make_cards


def test_make_cards_success():
    """正常情況：AI 回覆格式正確，應解析出卡片。"""
    # Arrange：準備假的 AI
    ask = make_fake_ask("Q: 什麼是分層？\nA: 依職責分開。\n\nQ: 什麼是 CI？\nA: 自動執行測試。")

    # Act：執行要測的函式
    result = make_cards("今天學分層架構與 CI", LEVELS[0], ask)

    # Assert：檢查結果
    assert result["ok"] is True
    assert result["cards"] == [
        {"q": "什麼是分層？", "a": "依職責分開。"},
        {"q": "什麼是 CI？", "a": "自動執行測試。"},
    ]


def test_make_cards_rejects_blank_notes():
    """錯誤情況：筆記只有空白時，應拒絕並提示使用者。"""
    ask = make_fake_ask("Q: 不該出現\nA: 不該出現")

    result = make_cards("   ", LEVELS[0], ask)

    assert result["ok"] is False
    assert result["cards"] == []
    assert "筆記" in result["message"]