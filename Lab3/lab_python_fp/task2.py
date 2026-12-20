# Задача 2: генератор случайных чисел
import random


def gen_random(num_count, begin, end):
    """Выдаёт num_count случайных целых чисел из диапазона [begin, end]."""
    for _ in range(num_count):
        yield random.randint(begin, end)


if __name__ == '__main__':
    print(list(gen_random(5, 1, 3)))
