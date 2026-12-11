"""Binary trees: a general binary tree, an ordered one and a Huffman tree."""

from .binary_tree import BinaryTree
from .huffman_tree import HuffmanTree, relative_frequencies
from .ordered_binary_tree import OrderedBinaryTree

__all__ = [
    "BinaryTree",
    "HuffmanTree",
    "OrderedBinaryTree",
    "relative_frequencies",
]
