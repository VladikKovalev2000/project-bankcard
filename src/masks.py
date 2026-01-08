def get_mask_card_number(number_card: str) -> str:
    """Принимает на вход номер карты и возвращает ее маску."""
    while len(number_card) != 16 or not number_card.isdigit():
        number_card = input("Номер карты должен состоять из 16 ЦИФР.\nПопробуйте снова, номер карты: ")

    masced = number_card[0:4] + number_card[4:6] + "******" + number_card[12:16]

    full_masced = " ".join(masced[i : i + 4] for i in range(0, len(number_card), 4))

    return full_masced


def get_mask_account(account_number: str) -> str:
    """Принимает на вход номер счета и возвращает его маску"""
    while len(account_number) != 20 or not account_number.isdigit():

        account_number = input("Номер счёта должен состоять из 20 ЦИФР.\nПопробуйте снова номер счёта: ")

    masced = "**" + account_number[16:20]

    return masced
