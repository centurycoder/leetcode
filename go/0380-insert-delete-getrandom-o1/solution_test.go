package solution

import "testing"

func TestRandomizedSetExample(t *testing.T) {
	set := Constructor()

	if !set.Insert(1) {
		t.Fatal("Insert(1) = false, want true")
	}
	if set.Remove(2) {
		t.Fatal("Remove(2) = true, want false")
	}
	if !set.Insert(2) {
		t.Fatal("Insert(2) = false, want true")
	}

	requireRandomMember(t, &set, map[int]struct{}{1: {}, 2: {}})

	if !set.Remove(1) {
		t.Fatal("Remove(1) = false, want true")
	}
	if set.Insert(2) {
		t.Fatal("Insert(2) for existing value = true, want false")
	}
	for range 32 {
		if got := set.GetRandom(); got != 2 {
			t.Fatalf("GetRandom() = %d, want 2", got)
		}
	}
}

func TestRandomizedSetBoundariesAndTransitions(t *testing.T) {
	const (
		minInt32 = -1 << 31
		maxInt32 = 1<<31 - 1
	)

	set := Constructor()
	if !set.Insert(minInt32) {
		t.Fatalf("Insert(%d) = false, want true", minInt32)
	}
	if set.Insert(minInt32) {
		t.Fatalf("duplicate Insert(%d) = true, want false", minInt32)
	}
	if set.Remove(maxInt32) {
		t.Fatalf("Remove(%d) = true, want false", maxInt32)
	}
	if !set.Insert(maxInt32) {
		t.Fatalf("Insert(%d) = false, want true", maxInt32)
	}

	requireRandomMember(t, &set, map[int]struct{}{minInt32: {}, maxInt32: {}})

	if !set.Remove(minInt32) {
		t.Fatalf("Remove(%d) = false, want true", minInt32)
	}
	if set.Remove(minInt32) {
		t.Fatalf("duplicate Remove(%d) = true, want false", minInt32)
	}
	requireRandomMember(t, &set, map[int]struct{}{maxInt32: {}})

	if !set.Remove(maxInt32) {
		t.Fatalf("Remove(%d) = false, want true", maxInt32)
	}
	if !set.Insert(minInt32) {
		t.Fatalf("reinsert(%d) = false, want true", minInt32)
	}
	requireRandomMember(t, &set, map[int]struct{}{minInt32: {}})
}

func requireRandomMember(t *testing.T, set *RandomizedSet, allowed map[int]struct{}) {
	t.Helper()
	for range 32 {
		got := set.GetRandom()
		if _, ok := allowed[got]; !ok {
			t.Fatalf("GetRandom() = %d, want a current set member", got)
		}
	}
}
