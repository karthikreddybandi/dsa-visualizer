# karthik_ds/__init__.py

# Import all data structures for easy access
from .linked_list import LinkedList
from .stack import Stack
from .queue import Queue
from .hash_table import HashTable
from .graph import Graph
from .avl_tree import AVLTree
from .bruteforce import BruteForce

# Define what gets imported when using: from karthik_ds import *
__all__ = [
    "LinkedList",
    "Stack",
    "Queue",
    "HashTable",
    "Graph",
    "AVLTree",
    "BruteForce"
]