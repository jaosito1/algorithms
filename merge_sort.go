package main

func MergeSort(arr []int) []int {
	// This is our base case,
	// we continue dividing until we have an array of size 1 or 0
	if len(arr) <= 1 {
		return arr
	}

	// Find the middle of the array
	mid := len(arr) / 2

	L := make([]int, mid)
	R := make([]int, len(arr)-mid)

	copy(L, arr[:mid])
	copy(R, arr[mid:])

	// This will get called until we have
	// an array of size 1
	L = MergeSort(L)
	R = MergeSort(R)

	// We merge the two arrays and return them to the next call in the stack
	return Merge(L, R)
}

func Merge(L, R []int) []int {
	n := len(R) + len(L)
	M := make([]int, n)

	i, j, k := 0, 0, 0

	// We add to M all the elements starting from the smallest
	// At one point we're going to run out from elements either for A or B
	for i < len(L) && j < len(R) {
		if L[i] <= R[j] {
			M[k] = L[i]
			i++
		} else {
			M[k] = R[j]
			j++
		}

		k++
	}

	// If there's remainder elements from L add them.
	// We can do this because each array is already sorted.
	for i < len(L) {
		M[k] = L[i]
		i++
		k++
	}

	// If there's remainder elements from R add them.
	for j < len(R) {
		M[k] = R[j]
		j++
		k++
	}

	return M
}
