package main

func BubbleSort(list []int) {
	n := len(list)

	for i := range n {
		swapped := false

		for j := 0; j < n-i-1; j++ {
			if list[j] > list[j+1] {
				swapped = true
				list[j], list[j+1] = list[j+1], list[j]
			}
		}

		if !swapped {
			break
		}
	}
}
