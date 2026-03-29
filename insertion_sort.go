package main

func InsertionSort(list []int) {
	n := len(list)

	for i := 1; i < n; i++ {
		j := 1

		for j > 0 && list[j] < list[j-1] {
			list[j], list[j-1] = list[j-1], list[j]
			j--
		}
	}
}
