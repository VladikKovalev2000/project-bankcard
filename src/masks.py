def get_mask_card_number(number_card: str) -> str:
    """Принимает на вход номер карты и возвращает ее маску."""
    while len(number_card) != 16 or number_card.isdigit() == False:
       number_card = input("Номер карты должен состоять из 16 ЦИФР.\nПопробуйте снова: ")

    masced = number_card[0:4] + number_card[4:6] + "******" + number_card[12:16]

    full_masced = " ".join(masced[i : i + 4] for i in range(0, len(number_card), 4))вы

    return full_masced


get_mask_card_number(number_card=input("Введите номер карты: "))


def get_mask_account(account_number: str) -> str:
    """Принимает на вход номер счета и возвращает его маску"""
    while len(account_number) != 20 or account_number.isdigit() == False:

        account_number = input("Номер счёта должен состоять из 20 ЦИФР.\nПопробуйте снова: ")

    masced = "**" + account_number[16:20]

    return masced


get_mask_account(account_number=input("Введите номер счёта: "))