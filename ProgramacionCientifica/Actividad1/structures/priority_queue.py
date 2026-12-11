import heapq


class PriorityQueue:

    def __init__(self, items=()):
        self._heap = [(priority, order, item)
                      for order, (priority, item) in enumerate(items)]
        heapq.heapify(self._heap)
        self._order = len(self._heap)

    def push(self, priority, item):
        heapq.heappush(self._heap, (priority, self._order, item))
        self._order += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot pop from an empty priority queue.")
        return heapq.heappop(self._heap)[2]

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek at an empty priority queue.")
        return self._heap[0][2]

    def is_empty(self):
        return not self._heap

    def size(self):
        return len(self._heap)

    def __len__(self):
        return len(self._heap)

    def __repr__(self):
        items = [(priority, item) for priority, _, item in sorted(self._heap)]
        return f"PriorityQueue(smallest first: {items})"
