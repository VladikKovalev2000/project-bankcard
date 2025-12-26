def filter_by_state(sort_state: list, status: str = "EXECUTED") -> list:
    """
    Фильтрует список словарей по значению ключа state.
    """
    filter_state = []
    for item in sort_state:
        if item.get("state", " ").upper() == status.upper():
            filter_state.append(item)

    return filter_state


print(
    filter_by_state(
        [
            {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
            {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
            {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
            {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
        ],
        status="CANCELED",
    )
)


def sort_by_date(date: list, sort_reverse: bool = True) -> list:
    """
    Принимает список словарей и необязательный параметр, задающий порядок сортировки (по умолчанию — убывание).
     Функция возвращает новый список, отсортированный по дате (date).
    """
    sort_date = sorted(date, key=lambda x: x["date"], reverse=sort_reverse)
    return sort_date


print(
    sort_by_date(
        [
            {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
            {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
            {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
            {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
        ],
        sort_reverse=False,
    )
)
