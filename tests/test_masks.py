from unittest.mock import patch
import pytest
from src.masks import get_mask_account, get_mask_card_number

# Проверки для get_mask_account.
@pytest.mark.parametrize("number, masks_number",  [("12345678901234567890","**7890"),
                                           ("12345678901234567891","**7891"),
                                           ("12345678901234567892", "**7892")])

def test_get_mask_account(number, masks_number):
    """Проверка правильности обработки данных."""
    assert get_mask_account(number) == masks_number


@patch("builtins.input", side_effect=["123456789012345678AA", "12345678901234567890"])

def test_get_mask_account_word_input(mock_input):
    """Проверка неверного ввода (с буквами)."""
    result = get_mask_account("")
    assert result == "**7890"


@patch("builtins.input", side_effect=["1234567890123456789", "12345678901234567890"])

def test_get_mask_account_invalid_len_input(mock_input):
    """Проверка неверного ввода (с числами)."""
    result = get_mask_account("")
    assert result == "**7890"


# Проверки для get_mask_card_number.
@pytest.mark.parametrize("number, masks_number",  [("1234567890123456","1234 56** **** 3456"),
                                           ("1234567890123450","1234 56** **** 3450"),
                                           ("1234567890123455", "1234 56** **** 3455")])

def test_get_mask_card_number(number, masks_number):
    """Проверка правильности обработки данных."""
    assert get_mask_card_number(number) == masks_number


@patch("builtins.input", side_effect=["12345678901234AA", "1234567890123456"])
def test_get_mask_card_number_word_input(mock_input):
    """Проверка неверного ввода (с буквами)."""
    result = get_mask_card_number("")
    assert result == "1234 56** **** 3456"


@patch("builtins.input", side_effect=["12345678901234", "1234567890123456"])
def test_get_mask_card_number_invalid_len_input(mock_input):
    """Проверка неверного ввода (с числами)."""
    result = get_mask_card_number("")
    assert result == "1234 56** **** 3456"