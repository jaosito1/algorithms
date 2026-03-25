package main

func BinarySearch() int {
	var (
		list   = []int{10, 20, 30, 50, 60, 80, 100, 110, 130, 170}
		target = 20
		left   = 0
		right  = len(list) - 1
	)

	for left <= right {
		m := left + (right-left)/2

		if list[m] == target {
			return m
		}

		if target < list[m] {
			right = m - 1
		} else {
			left = m + 1
		}
	}

	return -1
}
