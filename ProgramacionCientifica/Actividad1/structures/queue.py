from collections import deque


class Queue:
    """A queue: items leave in the same order they arrived."""

    def __init__(self, items=()):
        self._items = deque(items)

    def enqueue(self, item):
        """Add an item at the back."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the item at the front."""
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue.")
        return self._items.popleft()

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue.")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue has no items."""
        return not self._items

    def size(self):
        """Return the number of items."""
        return len(self._items)

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue(front -> back: {list(self._items)})"
