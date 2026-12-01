import random
import re
from pathlib import Path

MAX_ELEMENTS = 1_000_000
TYPES = ('Losowe', 'Rosnące', 'Malejące', 'Wiele powtórzeń')


def load_data(path):
    text = Path(path).read_text(encoding='utf-8-sig').strip()
    if not text:
        raise ValueError('Plik jest pusty.')
    tokens = re.split(r'[\s,;]+', text)
    if len(tokens) > MAX_ELEMENTS:
        raise ValueError('Maksymalna liczba elementów to 1 000 000.')
    try:
        return [int(token) for token in tokens]
    except ValueError:
        raise ValueError('Plik musi zawierać wyłącznie liczby całkowite bez nagłówka.') from None


def generate_data(count, minimum, maximum, kind):
    if not 1 <= count <= MAX_ELEMENTS:
        raise ValueError('Liczba elementów musi wynosić od 1 do 1 000 000.')
    if minimum > maximum:
        raise ValueError('Minimum nie może być większe od maksimum.')
    if kind == 'Wiele powtórzeń':
        pool = [random.randint(minimum, maximum) for _ in range(5)]
        return random.choices(pool, k=count)
    data = [random.randint(minimum, maximum) for _ in range(count)]
    if kind == 'Rosnące':
        data.sort()
    elif kind == 'Malejące':
        data.sort(reverse=True)
    return data
