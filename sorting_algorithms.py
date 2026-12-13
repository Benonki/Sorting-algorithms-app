import random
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

def quick_sort(data):
    result = list(data)
    _quick_sort(result, 0, len(result) - 1)
    return result


def _quick_sort(arr, low, high):
    while low < high:
        pivot = arr[random.randint(low, high)]
        lt, i, gt = low, low, high
        while i <= gt:
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1
        if lt - low < high - gt:
            _quick_sort(arr, low, lt - 1)
            low = gt + 1
        else:
            _quick_sort(arr, gt + 1, high)
            high = lt - 1


def merge_sort(data):
    result = list(data)
    if len(result) > 1:
        _merge_sort(result, 0, len(result))
    return result


def _merge_sort(arr, low, high):
    if high - low < 2:
        return
    mid = (low + high) // 2
    _merge_sort(arr, low, mid)
    _merge_sort(arr, mid, high)
    merged = []
    i, j = low, mid
    while i < mid and j < high:
        if arr[i] <= arr[j]:
            merged.append(arr[i])
            i += 1
        else:
            merged.append(arr[j])
            j += 1
    arr[low:high] = merged + arr[i:mid] + arr[j:high]


def shell_sort(data):
    result = list(data)
    size = len(result)
    gap = 1
    while gap < size // 3:
        gap = 3 * gap + 1
    while gap > 0:
        for i in range(gap, size):
            value = result[i]
            j = i
            while j >= gap and result[j - gap] > value:
                result[j] = result[j - gap]
                j -= gap
            result[j] = value
        gap //= 3
    return result

def is_sorted(data):
    return all(data[i] <= data[i + 1] for i in range(len(data) - 1))


ALGORITHMS = {
    'Sortowanie szybkie (Quick sort)': quick_sort,
    'Sortowanie przez scalanie (Merge sort)': merge_sort,
    'Sortowanie przez kopcowanie (Heap sort)': heap_sort,
    'Sortowanie Shella (Shell sort)': shell_sort,
    'Sortowanie przez zliczanie (Counting sort)': counting_sort,
    'Sortowanie pozycyjne (Radix sort)': radix_sort,
}
