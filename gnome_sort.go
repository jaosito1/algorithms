package main

func GnomeSort(list []int) {
	i := 0

	for i < len(list) {
		if i == 0 || list[i] >= list[i-1] {
			i++
		} else {
			list[i], list[i-1] = list[i-1], list[i]
			i--
		}
	}
}
