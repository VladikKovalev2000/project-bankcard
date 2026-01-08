import pytest
from src.processing import sort_by_date, filter_by_state

@pytest.fixture
def my_list():
    """Данные для проверки."""
    return [
            {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
            {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
            {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
            {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.4194441"}
    ]

# Проверка функции sort_by_date
def test_sort_by_date(my_list):
    """Проверка по убыванию даты."""
    assert sort_by_date(my_list) == [
            {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
            {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.4194441"},
            {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
            {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"}
    ]


def test_sort_by_date_status(my_list):
    """Проверка по возрастанию даты."""
    assert sort_by_date(my_list, False) == [
            {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
            {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
            {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.4194441"},
            {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"}
    ]


def test_sort_by_date_empty():
    """Проверка обработки пустого списка."""
    assert sort_by_date([]) == []


# Проверка функции filter_by_state.
def test_filter_by_state_no_status(my_list):
    """Проверка обработки без второго значения."""
    assert filter_by_state(my_list) == [
            {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
            {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
    ]


def test_filter_by_state(my_list):
    """Проверка обработки с явным значением."""
    assert filter_by_state(my_list, "CANCELED") == [
            {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
            {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.4194441"}
    ]


def test_filter_by_state_empty():
    """Проверка обработки пустого списка."""
    assert filter_by_state([]) == []