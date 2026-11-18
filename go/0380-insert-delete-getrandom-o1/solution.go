package solution

import "math/rand"

type RandomizedSet struct {
	values       []int
	indexByValue map[int]int
}

func Constructor() (set RandomizedSet) {
	return RandomizedSet{
		values:       []int{},
		indexByValue: map[int]int{},
	}
}

func (set *RandomizedSet) Insert(val int) (inserted bool) {
	if _, existed := set.indexByValue[val]; existed {
		return false
	}
	set.values = append(set.values, val)
	set.indexByValue[val] = len(set.values) - 1
	return true
}

func (set *RandomizedSet) Remove(val int) (removed bool) {

	if index, existed := set.indexByValue[val]; existed {

		// move last value to the deleted postion (if it's not the last one) and update index map
		if index != len(set.values)-1 {
			lastValue := set.values[len(set.values)-1]
			set.values[index] = lastValue
			set.indexByValue[lastValue] = index
		}

		// sort the list
		set.values = set.values[:len(set.values)-1]
		delete(set.indexByValue, val)
		return true
	}
	return false
}

func (set *RandomizedSet) GetRandom() (value int) {

	index := rand.Intn(len(set.values))
	return set.values[index]
}
