
import json
import sys

from lab_python_fp.task1 import field
from lab_python_fp.task2 import gen_random
from lab_python_fp.task3 import Unique
from lab_python_fp.task5 import print_result
from lab_python_fp.task6 import cm_timer_1


@print_result
def f1(data):
    """Извлечение уникальных названий вакансий, удаление дубликатов и сортировка."""
    jobs = field(data, 'job-name')
    unique_jobs = Unique(jobs, ignore_case=True)

    return sorted(unique_jobs, key=lambda x: x.lower())


@print_result
def f2(jobs):
    """Выбор вакансий, начинающихся со слова «программист»."""
    return list(
        filter(
            lambda x: x.lower().startswith('программист'),
            jobs
        )
    )


@print_result
def f3(jobs):
    """Добавление информации об опыте Python."""
    return list(
        map(
            lambda x: x + ' с опытом Python',
            jobs
        )
    )


@print_result
def f4(jobs):
    """Добавление случайной зарплаты к каждой вакансии."""
    salaries = gen_random(len(jobs), 100000, 200000) #от 100 до 200 тыс

    return [
        f'{job}, зарплата {salary} руб.'
        for job, salary in zip(jobs, salaries)
    ]


def main():
    if len(sys.argv) < 2:
        print('Ошибка: укажите путь к JSON-файлу.')
        print('Пример: python3 -m lab_python_fp.task7 vacancies.json')
        return

    path = sys.argv[1]

    try:
        with open(path, 'r', encoding='utf-8') as file:
            data = json.load(file)

    except FileNotFoundError:
        print(f'Ошибка: файл "{path}" не найден.')
        return

    except json.JSONDecodeError:
        print('Ошибка: файл содержит некорректный JSON.')
        return

    if not isinstance(data, list):
        print('Ошибка: JSON должен содержать список вакансий.')
        return

    with cm_timer_1():
        result = f1(data)
        result = f2(result)
        result = f3(result)
        result = f4(result)


if __name__ == '__main__':
    main()
