from collections import OrderedDict


class LRUCache:
    # Idea from the research notes (Justin Ellis, "Building a fully typed LRU Cache"):
    # use a single OrderedDict as both the hash map and the recency order.
    # move_to_end and popitem(last=False) are O(1), so get and put are O(1).
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = OrderedDict()  # least recently used first, most recent last

    def get(self, key):
        if key not in self.items:
            return -1
        self.items.move_to_end(key)  # a get counts as a use
        return self.items[key]

    def put(self, key, value):
        if self.capacity <= 0:
            return
        if key in self.items:
            self.items[key] = value
            self.items.move_to_end(key)
            return
        if len(self.items) >= self.capacity:
            self.items.popitem(last=False)  # evict least recently used
        self.items[key] = value
