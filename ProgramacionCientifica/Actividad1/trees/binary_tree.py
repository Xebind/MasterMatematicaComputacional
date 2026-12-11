from structures import Queue, Stack


class BinaryTree:

    def __init__(self):
        self._root = None
        self._left_tree = None
        self._right_tree = None

    @property
    def root(self):
        return self._root

    @property
    def left_tree(self):
        return self._left_tree

    @property
    def right_tree(self):
        return self._right_tree

    def is_empty(self):
        return self._root is None

    def num_elements(self):
        if self.is_empty():
            return 0
        else:
            return 1 + self._left_tree.num_elements() + self._right_tree.num_elements()

    def pre_order(self):
        if self.is_empty():
            raise ValueError(
                "The tree is empty: cannot traverse it in pre-order.")
        result = [self._root]
        if not self._left_tree.is_empty():
            result += self._left_tree.pre_order()
        if not self._right_tree.is_empty():
            result += self._right_tree.pre_order()
        return result

    def in_order(self):
        if self.is_empty():
            raise ValueError(
                "The tree is empty: cannot traverse it in in-order.")
        result = []
        if not self._left_tree.is_empty():
            result += self._left_tree.in_order()
        result.append(self._root)
        if not self._right_tree.is_empty():
            result += self._right_tree.in_order()
        return result

    def pre_order_iterative(self):
        if self.is_empty():
            raise ValueError(
                "The tree is empty: cannot traverse it in pre-order.")
        result = []
        stack = Stack([self])
        while not stack.is_empty():
            tree = stack.pop()
            result.append(tree.root)
            if not tree.right_tree.is_empty():
                stack.push(tree.right_tree)
            if not tree.left_tree.is_empty():
                stack.push(tree.left_tree)
        return result

    def in_order_iterative(self):
        if self.is_empty():
            raise ValueError(
                "The tree is empty: cannot traverse it in in-order.")
        result = []
        stack = Stack()
        current = self
        while not stack.is_empty() or not current.is_empty():
            while not current.is_empty():
                stack.push(current)
                current = current.left_tree
            tree = stack.pop()
            result.append(tree.root)
            current = tree.right_tree
        return result

    def breadth_first(self):
        if self.is_empty():
            raise ValueError(
                "The tree is empty: "
                "cannot traverse it in breadth-first order.")
        result = []
        queue = Queue([self])
        while not queue.is_empty():
            tree = queue.dequeue()
            result.append(tree.root)
            if not tree.left_tree.is_empty():
                queue.enqueue(tree.left_tree)
            if not tree.right_tree.is_empty():
                queue.enqueue(tree.right_tree)
        return result
