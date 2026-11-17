package solution

type Node struct {
	key   int
	value int
	prev  *Node
	next  *Node
}

type LRUCache struct {
	cache map[int]*Node

	capacity  int
	dummyHead *Node
	dummyTail *Node
}

func Constructor(capacity int) LRUCache {
	cache := LRUCache{
		capacity:  capacity,
		cache:     make(map[int]*Node, capacity),
		dummyHead: &Node{},
		dummyTail: &Node{},
	}
	cache.dummyHead.next = cache.dummyTail
	cache.dummyTail.prev = cache.dummyHead
	return cache
}

func (c *LRUCache) Get(key int) int {
	node, exist := c.cache[key]
	if !exist {
		return -1
	}

	// if already at head, do nothing
	if c.dummyHead.next == node {
		return node.value
	}

	// remove from current position
	node.prev.next = node.next
	node.next.prev = node.prev

	// promote it to the very beginning
	next := c.dummyHead.next
	c.dummyHead.next = node
	node.next = next
	next.prev = node
	node.prev = c.dummyHead

	return node.value
}

func (c *LRUCache) Put(key int, value int) {
	// check if that's an update
	node, exist := c.cache[key]
	if exist {
		node.value = value
		c.Get(key)
		return
	}

	if len(c.cache) >= c.capacity {
		// evict one
		tail := c.dummyTail.prev

		if tail != c.dummyHead {
			keyToEvict := tail.key
			delete(c.cache, keyToEvict)
			tail.prev.next = tail.next
			c.dummyTail.prev = tail.prev
		}
	}
	node = &Node{
		key:   key,
		value: value,
	}
	c.cache[key] = node
	next := c.dummyHead.next
	node.next = next
	node.prev = c.dummyHead
	c.dummyHead.next = node
	next.prev = node
}
