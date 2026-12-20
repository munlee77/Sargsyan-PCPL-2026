# Задача 3: итератор, пропускающий дубликаты
class Unique(object):
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get('ignore_case', False)
        self.items = iter(items)
        self.used = set()

    def _key(self, item):
        """Ключ для сравнения: строки приводим к нижнему регистру, если ignore_case=True."""
        if self.ignore_case and isinstance(item, str):
            return item.lower()
        return item

    def __next__(self):
        for item in self.items:
            key = self._key(item)
            if key not in self.used:
                self.used.add(key)
                return item
        raise StopIteration

    def __iter__(self):
        return self


if __name__ == '__main__':
    from lab_python_fp.task2 import gen_random

    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(list(Unique(data)))

    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))

    print(list(Unique(gen_random(10, 1, 3))))
