from typing import Iterator


def filter_by_currency(transaction_f: list[dict], currency: str = "USD") -> Iterator[list]:
    """
    Функция принимает на вход список словарей, представляющих транзакции.
    Возвращает итератор, где валюта операции соответствует заданной (например, USD).
    :param transaction_f: Список словарей.
    :param currency: Валюта операции.
    """
    if not transaction_f:
        raise TypeError("Список транзакций не может быть пустым.")
    for item in transaction_f:
        if item["operationAmount"]["currency"]["code"].upper() == currency.upper():
            yield item


def transaction_descriptions(transaction_d: list[dict]) -> Iterator[str]:
    """
    Принимает список словарей с транзакциями и возвращает описание каждой операции по очереди.
    :param transaction_d: Список словарей.
    """
    if not transaction_d:
        raise TypeError("Список транзакций не может быть пустым.")
    for item in transaction_d:
        yield item["description"]


def card_number_generator(start: int, stop: int) -> Iterator[list]:
    """
    Выдает номера банковских карт.
    Генератор может сгенерировать номера карт в заданном диапазоне от 0000 0000 0000 0001 до 9999 9999 9999 9999.
    :param start: Начало отсчёта.
    :param stop: Конец отсчёта.
    """
    if start and stop < 0:
        raise TypeError("Введите корректные значения 'start' и 'stop'.")
    stop += 1
    for x in range(start, stop):
        num = 0
        num += x
        num_card = str(num).zfill(16)
        formated_num = " ".join([num_card[i : i + 4] for i in range(0, len(num_card), 4)])
        yield formated_num
