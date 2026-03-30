package main

func Quicksort(arr []int, lo, hi int) {
	// Base case
	if lo >= hi {
		return
	}

	part := partition(arr, lo, hi)
	Quicksort(arr, lo, part-1)
	Quicksort(arr, part+1, hi)
}

func partition(arr []int, lo, hi int) int {
	pivot := arr[hi]
	i := lo - 1

	for j := lo; j < hi; j++ {
		if arr[j] <= pivot {
			i++

			arr[j], arr[i] = arr[i], arr[j]
		}
	}

	i++
	arr[hi] = arr[i]
	arr[i] = pivot

	return i
}
