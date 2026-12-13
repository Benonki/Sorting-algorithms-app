import platform
import statistics
import time

from data_service import generate_data
from sorting_algorithms import ALGORITHMS, is_sorted

REPETITIONS = 5
LARGE_DATA_REPETITIONS = 3
LARGE_DATA_THRESHOLD = 500_000
RESULTS_FILE = 'wyniki.csv'

SHORT_NAMES = {
    'Sortowanie szybkie (Quick sort)': 'Quick',
    'Sortowanie przez scalanie (Merge sort)': 'Merge',
    'Sortowanie przez kopcowanie (Heap sort)': 'Heap',
    'Sortowanie Shella (Shell sort)': 'Shell',
    'Sortowanie przez zliczanie (Counting sort)': 'Counting',
    'Sortowanie pozycyjne (Radix sort)': 'Radix',
}
COLUMN_NAMES = [SHORT_NAMES.get(name, name) for name in ALGORITHMS]
csv_rows = []

def measure(algorithm, data, repetitions):
    """Runs the algorithm several times on the same data and returns the median time in ms."""
    times = []
    for _ in range(repetitions):
        start = time.perf_counter()
        result = algorithm(data)
        times.append(time.perf_counter() - start)
        if not is_sorted(result) or len(result) != len(data):
            raise RuntimeError('Wynik NIE jest poprawnie posortowany!')
    return statistics.median(times) * 1000

def run_test(test_name, parameter, count, minimum, maximum, kind):
    """Generates one data set and measures every algorithm on it."""
    data = generate_data(count, minimum, maximum, kind)
    repetitions = LARGE_DATA_REPETITIONS if count >= LARGE_DATA_THRESHOLD else REPETITIONS
    row = [parameter]
    for algorithm in ALGORITHMS.values():
        try:
            row.append(f'{measure(algorithm, data, repetitions):.2f}')
        except ValueError:
            row.append('BŁĄD')
    print(f'{parameter:>18}' + ''.join(f'{value:>11}' for value in row[1:]), flush=True)
    csv_rows.append([test_name] + row)

def print_header(title, column_label):
    print(f'\n=== {title} === (czas w ms, mediana)')
    print(f'{column_label:>18}' + ''.join(f'{name:>11}' for name in COLUMN_NAMES))

def save_results(path):
    with open(path, 'w', encoding='utf-8-sig') as file:
        file.write(';'.join(['Test', 'Parametr'] + COLUMN_NAMES) + '\n')
        for row in csv_rows:
            file.write(';'.join(row).replace('.', ',') + '\n')

def main():
    print('Środowisko testowe:')
    print(f'  System:    {platform.system()} {platform.release()}')
    print(f'  Procesor:  {platform.processor()}')
    print(f'  Python:    {platform.python_version()}')
    print(f'  Powtórzeń: {REPETITIONS} ({LARGE_DATA_REPETITIONS} dla n >= {LARGE_DATA_THRESHOLD:,})'
          .replace(',', ' '))

    print_header('TEST 1: rozmiar danych (losowe, zakres 0-10 000)', 'n')
    for count in (1_000, 10_000, 100_000, 1_000_000):
        run_test('T1 rozmiar', str(count), count, 0, 10_000, 'Losowe')

    print_header('TEST 2: organizacja danych (n = 100 000, zakres 0-10 000)', 'organizacja')
    for kind in ('Losowe', 'Rosnące', 'Malejące', 'Wiele powtórzeń'):
        run_test('T2 organizacja', kind, 100_000, 0, 10_000, kind)

    print_header('TEST 3: zakres wartości (n = 100 000, losowe, min = 0)', 'maksimum')
    for maximum in (100, 10_000, 1_000_000, 10_000_000, 100_000_000):
        run_test('T3 zakres', str(maximum), 100_000, 0, maximum, 'Losowe')

    print_header('TEST 4: liczby ujemne (n = 100 000, losowe)', 'zakres')
    run_test('T4 ujemne', '-10000 do 10000', 100_000, -10_000, 10_000, 'Losowe')

    save_results(RESULTS_FILE)
    print(f'\nGotowe. Wszystkie wyniki poprawnie posortowane. Zapisano do pliku {RESULTS_FILE}')


if __name__ == '__main__':
    main()