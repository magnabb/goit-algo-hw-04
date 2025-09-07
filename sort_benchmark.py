import pathlib
import timeit
import matplotlib.pyplot as plt
import pandas as pd


def to_list(url):
    try:
        content = url.read_text()

        lines = content.split('\n')

        data_list = []
        for line in lines:
            line = line.strip()
            if line:
                try:
                    if '.' in line:
                        data_list.append(float(line))
                    else:
                        data_list.append(int(line))
                except ValueError:
                    pass

        return data_list

    except Exception as e:
        print(f"Помилка при обробці файлу: {e}")
        return None


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    # Спочатку об'єднайте менші елементи
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # Якщо в лівій або правій половині залишилися елементи,
    # додайте їх до результату
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


res = {}
for file in pathlib.Path(__file__).parent.joinpath('sorting_data').iterdir():
    list = to_list(file)

    if not file.name in res:
        res[file.name] = {}

    for stmt in ['sorted(list)', 'insertion_sort(list)', 'merge_sort(list)']:
        res[file.name][stmt] = timeit.timeit(stmt, number=10, globals=globals()) * 100

df = pd.DataFrame.from_dict(res)
print(df.to_string())

ax = df.plot(kind='bar', figsize=(14, 7), rot=0)
from textwrap import wrap

labels = ['\n'.join(wrap(str(name), width=28)) for name in df.index]
ax.set_xticklabels(labels, ha='center')

for container in ax.containers:
    ax.bar_label(container, fmt='%.3f')

plt.ylabel('Time (ms)')
plt.title('Sorting Algorithm Performance Comparison')

plt.tight_layout()
plt.show()
