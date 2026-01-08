import pytest
from src.widget import mask_account_card, get_date
from unittest.mock import patch

@pytest.mark.parametrize("name_num_card, cod_card", [
    ("Visa Platinum 7000792289606361", "Visa Platinum 7000 79** **** 6361"),
    ("Счет 70007922896063611223", "Счет **1223")
])

def test_mask_account_card(name_num_card, cod_card):
    """Первоначальный тест работы функции."""
    assert mask_account_card(name_num_card) == cod_card


def test_mask_account_card_empty():
    """Проверка пустого ввода."""
    with pytest.raises(ValueError):
        get_date("")


def test_mask_account_card_probel():
    """Проверка ввода без пробела."""
    with pytest.raises(ValueError):
        get_date("Visa Platinum7000792289606361")

@patch("builtins.input", side_effect=["Visa Platinum 123456789012345", "1234567890123456"])
def test_mask_account_card_error_num(mock_input):
    """Обработка номера карты с ошибкой ввода (нехватки числа)."""
    result = mask_account_card("Visa Platinum ")
    assert result == "Visa Platinum 1234 56** **** 3456"


@patch("builtins.input", side_effect=["Visa Platinum 123456789012345A", "1234567890123456"])
def test_mask_account_card_error_word(mock_input):
    """Обработка номера карты с ошибкой ввода (буквы)."""
    result = mask_account_card("Visa Platinum ")
    assert result == "Visa Platinum 1234 56** **** 3456"


@patch("builtins.input", side_effect=["Счет 1234567890123456789", "12345678901234567890"])
def test_mask_account_card_error_num_score(mock_input):
    """Обработка номера счета с ошибкой ввода (нехватки числа)."""
    result = mask_account_card("Счет ")
    assert result == "Счет **7890"


@patch("builtins.input", side_effect=["Счет 123456789012345678AA", "12345678901234567890"])
def test_mask_account_card_error_word_score(mock_input):
    """Обработка номера счета с ошибкой ввода (букв)."""
    result = mask_account_card("Счет ")
    assert result == "Счет **7890"


# Проверка работы функции fix_date
@pytest.mark.parametrize("date, fix_date", [
    ("2024-03-11T02:26:18.671407", "11.03.2024"),
    ("2025-04-22T13:37:29.782518", "22.04.2025"),
])
def test_get_date(date, fix_date):
    """Проверка работы функции fix_date."""
    assert get_date(date) == fix_date


def test_get_date_empty_raise():
    """Проверка пустого ввода."""
    with pytest.raises(ValueError):
        get_date("")


def test_get_date_format_raise():
    """Проверка неправильного формата."""
    with pytest.raises(ValueError):
        get_date("2025-04-22T13:37:29.")