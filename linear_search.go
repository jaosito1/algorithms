package main

func LinearSearchUnsorted() int {
	list := []int{170, 20, 80, 30, 60, 50, 110, 100, 130, 10}
	x := 50

	for i, val := range list {
		if val == x {
			return i
		}
	}

	return -1
}

func LinearSearchSorted() int {
	list := []int{10, 20, 30, 50, 60, 80, 100, 110, 130, 170}
	x := 100

	for i, val := range list {
		if val == x {
			return i
		}

		if val > x {
			return -1
		}
	}

	return -1
}
