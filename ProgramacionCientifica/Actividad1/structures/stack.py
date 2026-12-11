class Stack:
    """A stack: the last element pushed is the first one popped."""

    def __init__(self, items=()):
        self._items = list(items)

    def push(self, item):
        """Add an item to the top."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack.")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack.")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack has no items."""
        return not self._items

    def size(self):
        """Return the number of items."""
        return len(self._items)

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Stack(bottom -> top: {self._items})"
