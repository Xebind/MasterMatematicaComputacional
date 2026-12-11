from structures import PriorityQueue

from .binary_tree import BinaryTree


class HuffmanTree(BinaryTree):

    def __init__(self):
        super().__init__()
        self._symbol = None
        self._parent = None
        self._leaves = {}

    @property
    def symbol(self):
        return self._symbol

    @property
    def parent(self):
        return self._parent

    def is_leaf(self):
        return (not self.is_empty() and self._left_tree.is_empty()
                and self._right_tree.is_empty())

    def _make_leaf(self, symbol, frequency):
        self._root = frequency
        self._symbol = symbol
        self._left_tree = type(self)()
        self._right_tree = type(self)()
        return self

    def _make_parent(self, left, right):
        self._root = left.root + (0 if right.is_empty() else right.root)
        self._symbol = None
        self._left_tree = left
        self._right_tree = right
        left._parent = self
        right._parent = self
        return self

    def build_from_frequencies(self, frequencies):
        if not frequencies:
            raise ValueError(
                "At least one symbol is needed to build a Huffman tree.")
        if any(frequency <= 0 for frequency in frequencies.values()):
            raise ValueError("Every frequency must be positive.")
        leaves = {symbol: type(self)()._make_leaf(symbol, frequency)
                  for symbol, frequency in frequencies.items()}
        queue = PriorityQueue(
            (leaf.root, leaf) for leaf in leaves.values())
        while queue.size() > 1:
            smallest = queue.pop()
            second = queue.pop()
            parent = type(self)()._make_parent(smallest, second)
            queue.push(parent.root, parent)
        last = queue.pop()
        if len(leaves) == 1:
            self._make_parent(last, type(self)())
        else:
            self._make_parent(last.left_tree, last.right_tree)
        self._parent = None
        self._leaves = leaves
        return self

    def symbols(self):
        return list(self._leaves)

    def code_of(self, symbol):
        if symbol not in self._leaves:
            raise KeyError(f"The symbol {symbol!r} is not in the tree.")
        node = self._leaves[symbol]
        bits = []
        while node.parent is not None:
            bits.append("0" if node.parent.left_tree is node else "1")
            node = node.parent
        return "".join(reversed(bits))

    def symbol_of(self, code):
        node = self
        for bit in code:
            if bit == "0":
                node = node.left_tree
            elif bit == "1":
                node = node.right_tree
            else:
                raise ValueError(
                    f"Invalid bit {bit!r}: "
                    "a code may only contain '0' and '1'.")
            if node.is_empty():
                raise ValueError(f"{code!r} is not a valid code in this tree.")
        if not node.is_leaf():
            raise ValueError(
                f"{code!r} is incomplete: it does not reach a symbol.")
        return node.symbol

    def code_table(self):
        return {symbol: self.code_of(symbol) for symbol in self._leaves}

    def encode(self, text):
        table = self.code_table()
        missing = set(text) - set(table)
        if missing:
            raise ValueError(
                f"These symbols are not in the tree: {sorted(missing)}")
        return "".join(table[symbol] for symbol in text)

    def decode(self, bits):
        result = []
        node = self
        for bit in bits:
            if bit == "0":
                node = node.left_tree
            elif bit == "1":
                node = node.right_tree
            else:
                raise ValueError(
                    f"Invalid bit {bit!r}: "
                    "the input may only contain '0' and '1'.")
            if node.is_empty():
                raise ValueError(
                    "The bit string is not a valid encoding for this tree.")
            if node.is_leaf():
                result.append(node.symbol)
                node = self
        if node is not self:
            raise ValueError("The bit string ends in the middle of a code.")
        return "".join(result)