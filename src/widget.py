from src.masks import get_mask_card_number, get_mask_account
from datetime import datetime
import re


def mask_account_card(name_num_card: str) -> str:
    """Создаём маску, которая принимает информацию, как о картах, так и о счетах"""
    if not name_num_card or " " not in name_num_card:
        raise ValueError("Входная строка должна содержать имя и номер, разделенные пробелом.")
    card_split = name_num_card.rsplit(" ", 1)
    num_card = card_split[1]
    if card_split[0] == "Счет":
        return f"{card_split[0]} {get_mask_account(num_card)}"
    else:
        return f"{card_split[0]} {get_mask_card_number(num_card)}"


# print(mask_account_card("Visa Platinum7000792289606361"))


def get_date(date_str: str) -> str:
    """Функция, которая принимает дату и время"""
    if not date_str:
        raise ValueError(f"Дата не может быть пустой.")
    pattern = r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d+$"
    if not re.match(pattern, date_str):
        raise ValueError("Неверный формат даты. Используйте формат YYYY-MM-DDTHH:MM:SS.SSSSSS")
    date_obj = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S.%f")
    formatted_date = date_obj.strftime("%d.%m.%Y")

    return formatted_date


# print(get_date("2025-04-22T13:37:29.123456"))
