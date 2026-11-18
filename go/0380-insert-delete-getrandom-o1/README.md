# 380. Insert Delete GetRandom O(1)

**Difficulty:** Medium

Implement `RandomizedSet` with the following Go API:

- `Constructor() RandomizedSet`: initialize the set.
- `Insert(val int) bool`: add `val` if it is absent; return whether it was added.
- `Remove(val int) bool`: remove `val` if it is present; return whether it was removed.
- `GetRandom() int`: return a uniformly random element. The set is guaranteed non-empty when called.

The standard solution stores elements in a slice and maps each value to its slice index. The implementation is shown below.

## Example

```text
Operations: ["RandomizedSet", "insert", "remove", "insert", "getRandom", "remove", "insert", "getRandom"]
Arguments:  [[], [1], [2], [2], [], [1], [2], []]
Output:     [null, true, false, true, 2, true, false, 2]
```

`getRandom` may return any current element; each element must have equal probability.

## Constraints

- `-2^31 <= val <= 2^31 - 1`
- At most `200000` calls to `insert`, `remove`, and `getRandom`.
- `getRandom` is called only when the set is non-empty.

## Standard Solution

Use the slice for random indexing and the map for average O(1) membership checks. To remove an element without shifting the slice, move the last element into its slot, update that element's map index, then truncate the slice. `rand.Intn` chooses uniformly from all valid indices.

```go
package solution

import "math/rand"

type RandomizedSet struct {
	values       []int
	indexByValue map[int]int
}

func Constructor() RandomizedSet {
	return RandomizedSet{
		indexByValue: make(map[int]int),
	}
}

func (set *RandomizedSet) Insert(val int) bool {
	if _, exists := set.indexByValue[val]; exists {
		return false
	}
	set.indexByValue[val] = len(set.values)
	set.values = append(set.values, val)
	return true
}

func (set *RandomizedSet) Remove(val int) bool {
	index, exists := set.indexByValue[val]
	if !exists {
		return false
	}

	lastIndex := len(set.values) - 1
	lastValue := set.values[lastIndex]
	if index != lastIndex {
		set.values[index] = lastValue
		set.indexByValue[lastValue] = index
	}
	set.values = set.values[:lastIndex]
	delete(set.indexByValue, val)
	return true
}

func (set *RandomizedSet) GetRandom() int {
	return set.values[rand.Intn(len(set.values))]
}
```

Each operation runs in O(1) average time; the data structure uses O(n) space.

## Local Tests

```sh
go test ./go/0380-insert-delete-getrandom-o1
```
