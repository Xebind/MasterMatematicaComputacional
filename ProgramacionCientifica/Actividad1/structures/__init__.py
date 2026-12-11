"""Basic data structures used by the trees: a stack (LIFO), a queue (FIFO)
and a priority queue (smallest first).
"""

from .priority_queue import PriorityQueue
from .queue import Queue
from .stack import Stack

__all__ = ["PriorityQueue", "Queue", "Stack"]
