import functools
import logging
import sys
from typing import Optional, Any, Callable


def log(filename: Optional[str] = None) -> Callable:
    """
    Декоратор для логирования начала и конца выполнения функции,
    а также результатов или ошибок.

    Args:
        filename: имя файла для записи логов. Если None, логи выводятся в консоль.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: str, **kwargs: str) -> Any:
            # Настройка логирования
            logger = logging.getLogger(func.__name__)
            logger.setLevel(logging.INFO)

            # Очищаем существующие обработчики
            for handler in logger.handlers[:]:
                logger.removeHandler(handler)

            if filename:
                # Логирование в файл
                handler = logging.FileHandler(filename, encoding="utf-8")
            else:
                # Логирование в консоль (stdout вместо stderr)
                handler = logging.StreamHandler()
                handler.setStream(sys.stdout)  # Явно указываем stdout

            formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
            handler.setFormatter(formatter)
            logger.addHandler(handler)

            try:
                logger.info(f"Начало выполнения функции '{func.__name__}' с аргументами: args={args}, kwargs={kwargs}")
                result = func(*args, **kwargs)
                logger.info(f"Функция '{func.__name__}' успешно завершена. Результат: {result}")
                return result
            except Exception as e:
                logger.error(
                    f"Ошибка в функции '{func.__name__}': {type(e).__name__}: {str(e)} "
                    f"с аргументами: args={args}, kwargs={kwargs}"
                )
                raise
            finally:
                # Удаляем обработчик после использования
                logger.removeHandler(handler)
                handler.close()

        return wrapper

    return decorator


@log(filename="mylog.txt")
def my_function(x: int, y: int) -> int:
    return x + y


my_function(1, 2)
