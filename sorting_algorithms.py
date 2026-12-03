MAX_COUNTING_RANGE = 10_000_000


def counting_sort(data):
    if not data:
        return []
    low, high = min(data), max(data)
    size = high - low + 1
    if size > MAX_COUNTING_RANGE:
        raise ValueError('Zakres wartości (max - min) jest zbyt duży dla sortowania przez zliczanie. '
                         'Maksymalnie 10 000 000 możliwych wartości.')
    counts = [0] * size
    for value in data:
        counts[value - low] += 1
    for i in range(1, size):
        counts[i] += counts[i - 1]
    result = [0] * len(data)
    for value in reversed(data):
        counts[value - low] -= 1
        result[counts[value - low]] = value
    return result


def radix_sort(data):
    if not data:
        return []
    low = min(data)
    values = [value - low for value in data]
    largest = max(values)
    exp = 1
    while largest // exp > 0:
        buckets = [[] for _ in range(10)]
        for value in values:
            buckets[(value // exp) % 10].append(value)
        values = [value for bucket in buckets for value in bucket]
        exp *= 10
    return [value + low for value in values]


def heap_sort(data):
    result = list(data)
    size = len(result)
    for start in range(size // 2 - 1, -1, -1):
        _sift_down(result, start, size)
    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        _sift_down(result, 0, end)
    return result


def _sift_down(heap, root, size):
    while True:
        child = 2 * root + 1
        if child >= size:
            return
        if child + 1 < size and heap[child + 1] > heap[child]:
            child += 1
        if heap[root] >= heap[child]:
            return
        heap[root], heap[child] = heap[child], heap[root]
        root = child


def is_sorted(data):
    return all(data[i] <= data[i + 1] for i in range(len(data) - 1))


ALGORITHMS = {
    'Sortowanie przez zliczanie (Counting sort)': counting_sort,
    'Sortowanie pozycyjne (Radix sort)': radix_sort,
    'Sortowanie przez kopcowanie (Heap sort)': heap_sort,
}
