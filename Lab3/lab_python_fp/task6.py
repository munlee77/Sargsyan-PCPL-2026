# Задача 6: контекстные менеджеры для замера времени
import time
from contextlib import contextmanager


class cm_timer_1:
    """Реализация на основе класса (методы __enter__ и __exit__)."""

    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f'time: {time.time() - self.start:.2f}')
        return False


@contextmanager
def cm_timer_2():
    """Реализация с помощью contextlib."""
    start = time.time()
    try:
        yield
    finally:
        print(f'time: {time.time() - start:.2f}')


if __name__ == '__main__':
    with cm_timer_1():
        time.sleep(5.5)

    with cm_timer_2():
        time.sleep(5.5)
