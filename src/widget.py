from masks import get_mask_card_number, get_mask_account
from datetime import datetime


def mask_account_card(name_num_card: str) -> str:
    """Создаём маску которая принимает информацию,как о картах, так и о счетах"""
    card_split = name_num_card.rsplit(' ', 1)
    num_card = card_split[1]
    if card_split[0] == 'Счет':
        return f"{card_split[0]} {get_mask_account(num_card)}"
    else:
        return f"{card_split[0]} {get_mask_card_number(num_card)}"


print(mask_account_card("Visa Platinum 7000792289606361"))


def get_date(date_str: str) -> str:
    """Функция, которая принимает дату и время"""
    date_obj = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S.%f")

    return date_obj.strftime("%d.%m.%Y")


print(get_date("2024-03-11T02:26:18.671407"))
