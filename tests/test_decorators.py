import pytest
import os
from src.decorators import log


# Вспомогательные функции для тестирования
@log()
def successful_function(x, y):
    """Функция, которая успешно выполняется."""
    return x + y


@log()
def failing_function(x):
    """Функция, которая вызывает исключение."""
    if x < 0:
        raise ValueError("Отрицательное значение")
    return x**0.5


@log(filename="test_log.txt")
def file_logging_function():
    """Функция с логированием в файл."""
    return "Success"


class TestLogDecorator:
    def test_successful_execution_console(self, capsys):
        """Тест успешного выполнения функции с логированием в консоль."""
        result = successful_function(5, 3)

        # Проверяем результат
        assert result == 8

        # Проверяем вывод в консоль (теперь в stdout)
        captured = capsys.readouterr()
        assert "Начало выполнения функции 'successful_function'" in captured.out
        assert "Функция 'successful_function' успешно завершена. Результат: 8" in captured.out

    def test_exception_handling_console(self, capsys):
        """Тест обработки исключения с логированием в консоль."""
        with pytest.raises(ValueError, match="Отрицательное значение"):
            failing_function(-1)

        # Проверяем вывод в консоль
        captured = capsys.readouterr()
        assert "Начало выполнения функции 'failing_function'" in captured.out
        assert "Ошибка в функции 'failing_function': ValueError: Отрицательное значение" in captured.out

    def test_file_logging(self):
        """Тест логирования в файл."""
        # Удаляем файл, если он существует
        if os.path.exists("test_log.txt"):
            os.remove("test_log.txt")

        # Вызываем функцию
        result = file_logging_function()
        assert result == "Success"

        # Проверяем, что файл создан
        assert os.path.exists("test_log.txt")

        # Читаем содержимое файла
        with open("test_log.txt", "r", encoding="utf-8") as f:
            content = f.read()

        assert "Начало выполнения функции 'file_logging_function'" in content
        assert "Функция 'file_logging_function' успешно завершена. Результат: Success" in content

        # Очищаем после теста
        os.remove("test_log.txt")

    def test_multiple_calls(self, capsys):
        """Тест нескольких вызовов функции."""
        successful_function(1, 2)
        successful_function(3, 4)

        captured = capsys.readouterr()
        output_lines = [line for line in captured.out.strip().split("\n") if line]

        # Должно быть 4 строки: 2 начала и 2 завершения
        assert len(output_lines) == 4
        assert "Результат: 3" in output_lines[1]
        assert "Результат: 7" in output_lines[3]

    def test_kwargs_arguments(self, capsys):
        """Тест передачи аргументов через kwargs."""

        @log()
        def test_func(a, b=0):
            return a * b

        test_func(5, b=3)

        captured = capsys.readouterr()
        assert "args=(5,), kwargs={'b': 3}" in captured.out
        assert "Результат: 15" in captured.out

    def test_no_arguments(self, capsys):
        """Тест функции без аргументов."""

        @log()
        def no_args_func():
            return "No args"

        result = no_args_func()
        assert result == "No args"

        captured = capsys.readouterr()
        assert "Начало выполнения функции 'no_args_func'" in captured.out
        assert "Результат: No args" in captured.out


# Очистка после всех тестов
@pytest.fixture(autouse=True)
def cleanup_files():
    """Фикстура для очистки тестовых файлов после тестов."""
    yield
    # Удаляем тестовые файлы, если они остались
    if os.path.exists("test_log.txt"):
        os.remove("test_log.txt")
