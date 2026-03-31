from random import randint
from timeit import repeat

# Utils ======================================================================


def run_sorting_algorithm(algorithm: str, arr: list[int]) -> None:
    setup_code = f"from __main__ import {algorithm}"
    stmt = f"{algorithm}({arr})"

    times = repeat(setup=setup_code, stmt=stmt, repeat=3, number=10)
    print(f"Algorithme: {algorithm}. Durée d'exécution minimale: {min(times)}")


def randList(n: int, lim: int) -> list[int]:
    # Intialize array with length of n
    res = [0] * n

    for i in range(n - 1):
        res[i] = randint(0, lim - 1)

    return res


# Algorithms =================================================================


def pythonSort(arr: list[int]) -> None:
    arr.sort()


def selectionSort(arr: list[int]) -> None:
    for i in range(len(arr)):
        min_idx = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[min_idx], arr[i] = arr[i], arr[min_idx]


def bubbleSort(arr: list[int]) -> None:
    n = len(arr)
    swapped = False

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break


def cocktailSort(arr: list[int]) -> None:
    n = len(arr)
    start, end = 0, n - 1
    swapped = True

    while swapped:
        swapped = False

        for i in range(start, end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        if not swapped:
            break

        swapped = False
        end -= 1

        for i in range(end - 1, start - 1, -1):
            if arr[i] > arr[i + 1]:
                arr[i + 1], arr[i] = arr[i], arr[i + 1]
                swapped = True

        start += 1


# def insertionSortDesc(arr: list[int]) -> None:
#     n = len(arr)
#     j = 0
#
#     for i in range(n - 1):
#         ...
#         j += 1
#
#
# def gnomeSort(arr: list[int]) -> None: ...


# Main ======================================================================

if __name__ == "__main__":
    n = lim = 1000
    arr = randList(n, lim)

    run_sorting_algorithm(algorithm="pythonSort", arr=arr)
    run_sorting_algorithm(algorithm="selectionSort", arr=arr)
    run_sorting_algorithm(algorithm="bubbleSort", arr=arr)
    run_sorting_algorithm(algorithm="cocktailSort", arr=arr)
