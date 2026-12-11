from .binary_tree import BinaryTree


class OrderedBinaryTree(BinaryTree):

    def insert_element(self, element):
        if self.is_empty():
            self._root = element
            self._left_tree = type(self)()
            self._right_tree = type(self)()
        elif element <= self._root:
            self._left_tree.insert_element(element)
        else:
            self._right_tree.insert_element(element)

    def insert_element_iterative(self, element):
        current = self
        while not current.is_empty():
            if element <= current.root:
                current = current.left_tree
            else:
                current = current.right_tree
        current.insert_element(element)

    def has_element(self, element):
        if self.is_empty():
            return False
        elif self._root == element:
            return True
        elif element < self._root:
            return self._left_tree.has_element(element)
        else:
            return self._right_tree.has_element(element)

    @staticmethod
    def new(values, iterative=True):
        tree = OrderedBinaryTree()
        for v in values:
            if iterative:
                tree.insert_element_iterative(v)
            else:
                tree.insert_element(v)
        return tree
