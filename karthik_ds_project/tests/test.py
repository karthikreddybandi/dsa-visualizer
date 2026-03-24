from karthik_ds.queue import Queue
from karthik_ds.tree import BinaryTree
from karthik_ds.graph import Graph

# Queue Test
q = Queue()
q.enqueue(10)
q.enqueue(20)
print("Queue:", q.display())
print("Dequeue:", q.dequeue())

# Tree Test
bt = BinaryTree()
bt.insert(50)
bt.insert(30)
bt.insert(70)
bt.insert(20)
bt.insert(40)

print("Inorder Traversal:", bt.inorder())

# Graph Test
g = Graph()
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")

print("Graph:", g.display())
print("BFS:", g.bfs("A"))
print("DFS:", g.dfs("A"))

from karthik_ds.linked_list import LinkedList
from karthik_ds.stack import Stack
from karthik_ds.hash_table import HashTable

# Linked List Test
ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
print("Linked List:", ll.display())

ll.delete(20)
print("After Delete:", ll.display())

# Stack Test
st = Stack()
st.push(1)
st.push(2)
st.push(3)
print("Stack:", st.display())

print("Pop:", st.pop())
print("Peek:", st.peek())

# Hash Table Test
ht = HashTable()
ht.insert("name", "Karthik")
ht.insert("age", 22)

print("Name:", ht.get("name"))

ht.delete("age")
print("Hash Table:", ht.display())