package solution

import "testing"

func TestLRUCache(t *testing.T) {
	type operation struct {
		method string
		key    int
		value  int // Put argument or expected Get result.
	}

	tests := []struct {
		name     string
		capacity int
		steps    []operation
	}{
		{
			name:     "example one",
			capacity: 2,
			steps: []operation{
				{"put", 1, 1},
				{"put", 2, 2},
				{"get", 1, 1},
				{"put", 3, 3},
				{"get", 2, -1},
				{"put", 4, 4},
				{"get", 1, -1},
				{"get", 3, 3},
				{"get", 4, 4},
			},
		},
		{
			name:     "updating key at capacity preserves other key",
			capacity: 2,
			steps: []operation{
				{"get", 2, -1},
				{"put", 2, 6},
				{"get", 1, -1},
				{"put", 1, 5},
				{"put", 1, 2},
				{"get", 1, 2},
				{"get", 2, 6},
			},
		},
		{
			name:     "missing keys do not evict entries",
			capacity: 2,
			steps: []operation{
				{"get", 7, -1},
				{"put", 1, 10},
				{"put", 2, 20},
				{"get", 7, -1},
				{"put", 3, 30},
				{"get", 1, -1},
				{"get", 2, 20},
				{"get", 3, 30},
			},
		},
		{
			name:     "get refreshes recency repeatedly",
			capacity: 2,
			steps: []operation{
				{"put", 1, 10},
				{"put", 2, 20},
				{"get", 1, 10},
				{"get", 1, 10},
				{"put", 3, 30},
				{"get", 2, -1},
				{"get", 1, 10},
				{"put", 4, 40},
				{"get", 3, -1},
				{"get", 1, 10},
				{"get", 4, 40},
			},
		},
		{
			name:     "update refreshes recency without increasing size",
			capacity: 2,
			steps: []operation{
				{"put", 1, 10},
				{"put", 2, 20},
				{"put", 1, 11},
				{"get", 2, 20},
				{"put", 1, 12},
				{"put", 3, 30},
				{"get", 2, -1},
				{"get", 1, 12},
				{"get", 3, 30},
			},
		},
		{
			name:     "capacity one supports updates and repeated evictions",
			capacity: 1,
			steps: []operation{
				{"put", 1, 10},
				{"put", 1, 11},
				{"get", 1, 11},
				{"put", 2, 20},
				{"get", 1, -1},
				{"get", 2, 20},
				{"put", 3, 30},
				{"get", 2, -1},
				{"get", 3, 30},
			},
		},
		{
			name:     "zero and upper bound keys and values",
			capacity: 2,
			steps: []operation{
				{"put", 0, 0},
				{"put", 10000, 100000},
				{"get", 0, 0},
				{"get", 10000, 100000},
				{"put", 0, 100000},
				{"get", 0, 100000},
				{"put", 1, 0},
				{"get", 10000, -1},
				{"get", 1, 0},
			},
		},
		{
			name:     "evicted key can be reinserted with a new value",
			capacity: 2,
			steps: []operation{
				{"put", 1, 10},
				{"put", 2, 20},
				{"put", 3, 30},
				{"get", 1, -1},
				{"put", 1, 100},
				{"get", 2, -1},
				{"get", 1, 100},
				{"get", 3, 30},
			},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cache := Constructor(tt.capacity)
			for i, step := range tt.steps {
				switch step.method {
				case "put":
					cache.Put(step.key, step.value)
				case "get":
					if got := cache.Get(step.key); got != step.value {
						t.Fatalf("step %d: Get(%d) = %d, want %d", i+1, step.key, got, step.value)
					}
				default:
					t.Fatalf("step %d: unknown method %q", i+1, step.method)
				}
			}
		})
	}
}
