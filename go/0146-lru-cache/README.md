# 146. LRU Cache

**Difficulty:** Medium

Design a least recently used (LRU) cache with the following Go API:

- `Constructor(capacity int) LRUCache`: initialize a cache with positive capacity.
- `Get(key int) int`: return the stored value, or `-1` if absent. A successful lookup makes the key most recently used.
- `Put(key int, value int)`: insert or update a key, making it most recently used. If capacity is exceeded, evict the least recently used key.

Both `Get` and `Put` must run in **O(1) average time**.

## Example

```text
Operations: ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
Arguments:  [[2], [1,1], [2,2], [1], [3,3], [2], [4,4], [1], [3], [4]]
Output:     [null, null, null, 1, null, -1, null, -1, 3, 4]
```

## Constraints

- `1 <= capacity <= 3000`
- `0 <= key <= 10000`
- `0 <= value <= 100000`
- At most `200000` calls to `Get` and `Put` combined.

## Pitfall: Updating an Existing Key

In `Put`, check whether the key already exists before evicting an entry. If it exists, update its value and mark it most recently used without changing the cache size. Eviction is needed only when inserting a new key would exceed capacity.

Evicting first when the cache is full can incorrectly remove another key during an update. For example, with capacity `2` and entries `{2: 6, 1: 5}`, `Put(1, 2)` must retain key `2`, so `Get(2)` still returns `6`.

## Version 2 Design Notes

### Core Difficulty: Maintaining Invariants in Too Many Places

The map plus doubly linked list is the right data structure. The difficult part is mixing two responsibilities inside `Get` and `Put`:

- **Cache policy:** look up keys, update values, refresh recency, and choose an entry to evict.
- **List mechanics:** reconnect the pointers when removing or inserting a node.

The current implementation duplicates unlinking in `Get` and eviction, and duplicates front insertion in `Get` and `Put`. Each copy requires its own pointer reasoning. The eviction code also expresses unlinking differently from `Get`, even though both perform the same operation.

The goal for version 2 is **fewer places that manipulate pointers, not more boundary checks**. Establish the list operations once, then compose them to express cache behavior.

### Invariants to Preserve

1. Every map entry points to exactly one real node in the list, and every real node has a matching map entry with the same key and node identity. Sentinels are never stored in the map.
2. The first real node is most recently used; the last real node is least recently used.
3. Every real node `n` satisfies `n.prev.next == n` and `n.next.prev == n`.
4. After each public operation, the number of real nodes equals `len(c.cache)` and does not exceed capacity.

When debugging, check these invariants after each operation rather than reasoning about every endpoint case independently. A full traversal is useful for debugging, but must not be part of the final O(1) operations.

### Keep the Dummy Head and Tail

Keep both sentinels for version 2. They are not the source of the complexity: they remove endpoint special cases by giving every real node both a predecessor and a successor, including when it is the only cached entry.

The empty list has a single representation:

```go
dummyHead.next == dummyTail
dummyTail.prev == dummyHead
```

With `nil` endpoints, removing a node must branch on whether it has a predecessor or successor and update the cache's `head` or `tail` when it does not. Insertion must also handle the empty-list case. Those branches are manageable, but add precisely the boundary conditions that made the implementation difficult.

Two sentinel nodes add a small, fixed memory overhead per cache in exchange for uniform pointer operations. Sentinels must never be unlinked or evicted. With the problem's positive-capacity constraint, a full cache necessarily contains a real eviction victim, so an additional `victim != dummyHead` check is unnecessary.

### Extract Small List Operations

Keep the existing types and constructor. These are suggested helpers for the next implementation, not changes already applied to `solution.go`:

```go
// Precondition: node is a real node currently linked into the list.
func unlink(node *Node) {
	node.prev.next = node.next
	node.next.prev = node.prev
}

// Precondition: node is new or has been unlinked.
func (c *LRUCache) pushFront(node *Node) {
	node.prev = c.dummyHead
	node.next = c.dummyHead.next

	node.prev.next = node
	node.next.prev = node
}

func (c *LRUCache) moveToFront(node *Node) {
	if c.dummyHead.next == node {
		return
	}
	unlink(node)
	c.pushFront(node)
}
```

In `pushFront`, record the node's two neighbors first, then connect those neighbors back to the node. This avoids losing access to the old first node and works for an empty list because that neighbor is the tail sentinel.

The already-at-front check in `moveToFront` is an optimization, not a correctness requirement. Unlinking and reinserting the first real node would also work.

Use the helpers to keep the public methods focused on policy:

- **`Get`:** look up the node; return `-1` if absent; otherwise move it to the front and return its value.
- **`Put`, existing key:** update the value, move the known node to the front, and return without eviction. Call `moveToFront` directly instead of `Get`, avoiding a second map lookup just to refresh recency.
- **`Put`, new key:** if full, unlink `dummyTail.prev` and delete its map entry. Then create the new node, insert it at the front, and add its map entry.

All helpers use a fixed number of pointer operations, preserving O(1) average time for `Get` and `Put` and O(capacity) retained space.

### Implementation Order

1. Implement unlinking a known real node.
2. Implement front insertion of a new or unlinked node, including into an empty list.
3. Compose them to move an existing node to the front.
4. Add map lookup, value updates, and eviction policy.
5. Run the tests, especially capacity one, repeated access to the front node, and updates at full capacity.

The important distinction is **new/unlinked versus already linked**, not a growing collection of first-node, last-node, and only-node cases. Sentinels handle the endpoints; helpers centralize the pointer updates.

## Local Tests

```sh
go test ./go/0146-lru-cache
```

Tests cover the example, missing keys, lookup and update recency, updates without extra eviction, capacity one, boundary keys and values, and reinsertion after eviction.
