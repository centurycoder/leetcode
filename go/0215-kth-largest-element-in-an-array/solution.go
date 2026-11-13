package solution

type MinHeap struct {
	storage []int
}

// build a heap in place
func NewMinHeap(input []int) *MinHeap {
	heap := MinHeap{
		storage: input,
	}
	heap.build()

	return &heap
}

func (h *MinHeap) Add(elem int) {
	h.storage = append(h.storage, elem)
	h.filterUp(len(h.storage) - 1)
}

func (h *MinHeap) ReplaceTop(elem int) {
	h.storage[0] = elem
	h.filterDown(0)
}

func (h *MinHeap) Top() int {
	return h.storage[0]
}

func (h *MinHeap) build() {
	lastNonLeaf := (len(h.storage) - 2) / 2
	for i := lastNonLeaf; i >= 0; i-- {
		h.filterDown(i)
	}
}

func (h *MinHeap) filterUp(pos int) {
	var parent int
	for pos > 0 {
		parent = (pos - 1) / 2
		if h.storage[pos] < h.storage[parent] {
			swap(&h.storage[pos], &h.storage[parent])
		} else {
			break
		}
		pos = parent
	}
}

func swap(a, b *int) {
	tmp := *a
	*a = *b
	*b = tmp
}

func (h *MinHeap) filterDown(pos int) {
	left := 2*pos + 1
	right := 2*pos + 2

	smaller := pos
	if left < len(h.storage) && h.storage[left] < h.storage[smaller] {
		smaller = left
	}
	if right < len(h.storage) && h.storage[right] < h.storage[smaller] {
		smaller = right
	}
	if smaller != pos {
		swap(&h.storage[pos], &h.storage[smaller])
		h.filterDown(smaller)
	}
}

func findKthLargest(nums []int, k int) int {
	firstK := nums[:k]
	heap := NewMinHeap(firstK)
	for _, elem := range nums[k:] {
		if elem > heap.Top() {
			heap.ReplaceTop(elem)
		}
	}
	return heap.Top()
}
