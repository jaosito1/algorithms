package main

func SelectionSort(list []int) {
	n := len(list)

	for i := 0; i < n-1; i++ {
		minIdx := i

		for j := i + 1; j < n; j++ {
			if list[j] < list[minIdx] {
				minIdx = j
			}
		}

		if i != minIdx {
			list[i], list[minIdx] = list[minIdx], list[i]
		}
	}
}
