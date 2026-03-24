import tkinter as tk
from tkinter import messagebox
import math
import time

from karthik_ds.linked_list import LinkedList
from karthik_ds.stack import Stack
from karthik_ds.queue import Queue
from karthik_ds.hash_table import HashTable
from karthik_ds.graph import Graph
from karthik_ds.avl_tree import AVLTree


class DSAVisualizer:
    def __init__(self, root):
        self.root = root
        root.title("DSA Visualizer PRO MAX")
        root.geometry("1500x900")
        root.configure(bg="#1e1e2f")

        self.ll = LinkedList()
        self.stack = Stack()
        self.queue = Queue()
        self.hash = HashTable()
        self.graph = Graph()
        self.avl = AVLTree()
        self.avl_root = None

        self.last_collision_index = None

    # ---------- LEFT PANEL ----------
        left_frame = tk.Frame(root, bg="#2b2b3c", width=280)
        left_frame.pack(side="left", fill="y", padx=10, pady=10)

    # Title
        tk.Label(left_frame,
                text="DSA VISUALIZER",
                font=("Arial", 18, "bold"),
                fg="white", bg="#2b2b3c").pack(pady=15)

    # DS Selection
        tk.Label(left_frame, text="Select Data Structure",
                fg="#bbbbbb", bg="#2b2b3c",
                font=("Arial", 10, "bold")).pack(pady=(5, 2))

        self.option = tk.StringVar(value="LinkedList")

        tk.OptionMenu(left_frame, self.option,
              "LinkedList", "Stack", "Queue",
              "HashTable", "Graph", "AVLTree", "BruteForce"
              ).pack(pady=8, fill="x")
    # ---------- INPUT SECTION ----------
        tk.Label(left_frame, text="Enter Value 1",
                fg="white", bg="#2b2b3c").pack(pady=(15, 2))

        self.e1 = tk.Entry(left_frame, font=("Arial", 12))
        self.e1.pack(pady=5, fill="x", ipady=5)

        tk.Label(left_frame, text="Enter Value 2 (if needed)",
             fg="white", bg="#2b2b3c").pack(pady=(10, 2))

        self.e2 = tk.Entry(left_frame, font=("Arial", 12))
        self.e2.pack(pady=5, fill="x", ipady=5)
        

    # ---------- BUTTONS ----------
        btn_frame = tk.Frame(left_frame, bg="#2b2b3c")
        btn_frame.pack(pady=20, fill="x")

        tk.Button(btn_frame, text="Insert",
                bg="#4CAF50", fg="white",
                font=("Arial", 11, "bold"),
                height=2, command=self.insert).pack(fill="x", pady=5)

        tk.Button(btn_frame, text="Delete",
                bg="#E53935", fg="white",
                font=("Arial", 11, "bold"),
                height=2, command=self.delete).pack(fill="x", pady=5)

        tk.Button(btn_frame, text="Display",
                bg="#1E88E5", fg="white",
                font=("Arial", 11, "bold"),
                height=2, command=self.draw).pack(fill="x", pady=5)

        tk.Button(btn_frame, text="Run BFS",
                bg="#8E24AA", fg="white",
                font=("Arial", 11, "bold"),
                height=2, command=self.run_bfs).pack(fill="x", pady=5)

    # ---------- CANVAS ----------
        self.canvas = tk.Canvas(root,
                                width=1200,
                                height=850,
                                bg="#f5f5f5")  # light background
        self.canvas.pack(side="right", padx=10, pady=10)
        
    # ---------------- INSERT ----------------
    def insert(self):
        ds = self.option.get()
        v1 = self.e1.get()
        v2 = self.e2.get()

        if ds == "Stack":
            self.animate_stack_push(v1)
            self.stack.push(v1)

        elif ds == "Queue":
            self.animate_queue_enqueue(v1)
            self.queue.enqueue(v1)

        elif ds == "HashTable":
            index = self.hash._hash(v1)

            # collision detect
            if self.hash.table[index]:
                self.last_collision_index = index
            else:
                self.last_collision_index = None

            self.hash.insert(v1, v2)

        elif ds == "Graph":
            self.graph.add_edge(v1.upper(), v2.upper())

        elif ds == "LinkedList":
            self.ll.insert(v1)

        elif ds == "AVLTree":
            if not v1:
                messagebox.showerror("Error", "Enter value")
                return
            self.avl_root, rotation = self.avl.insert(self.avl_root, int(v1))
            self.animate_avl(rotation)

        self.draw()

    # ---------------- DELETE ----------------
    def delete(self):
        ds = self.option.get()

        if ds == "Stack":
            self.animate_stack_pop()
            self.stack.pop()

        elif ds == "Queue":
            self.animate_queue_dequeue()
            self.queue.dequeue()

        elif ds == "HashTable":
            self.hash.delete(self.e1.get())

        elif ds == "LinkedList":
            self.ll.delete(self.e1.get())

        elif ds == "AVLTree":
            self.avl_root, rotation = self.avl.delete(self.avl_root, int(self.e1.get()))
            self.animate_avl(rotation)

        self.draw()

    # ---------------- DRAW ----------------
    def draw(self):
        self.canvas.delete("all")

        ds = self.option.get()

        if ds == "LinkedList":
            self.draw_ll()
        elif ds == "Stack":
            self.draw_stack()
        elif ds == "Queue":
            self.draw_queue()
        elif ds == "HashTable":
            self.draw_hash()
        elif ds == "Graph":
            self.draw_graph()
        elif ds == "BruteForce":
            self.animate_bruteforce(self.e1.get(), self.e2.get())
        elif ds == "AVLTree":
            self.draw_avl(self.avl_root, 600, 80, 250)
        self.canvas.create_text(600, 30,
                        text=self.option.get(),
                        font=("Arial", 18, "bold"),
                        fill="#333")
    # ---------------- HASH TABLE ----------------
    def draw_hash(self):
        table = self.hash.display()

        x, y = 50, 50

        for i, bucket in enumerate(table):
            color = "red" if i == self.last_collision_index else "#90CAF9"

            # index box
            self.canvas.create_rectangle(x, y, x+100, y+40, fill=color)
            self.canvas.create_text(x+50, y+20, text=f"Index {i}")

            x2 = x + 120

            prev_x = None
            for key, val in bucket:
                self.canvas.create_rectangle(x2, y, x2+100, y+40, fill="#FFC107")
                self.canvas.create_text(x2+50, y+15, text=key)
                self.canvas.create_text(x2+50, y+30, text=val)

                if prev_x:
                    self.canvas.create_line(prev_x+100, y+20, x2, y+20, arrow=tk.LAST)

                prev_x = x2
                x2 += 120

            y += 80
    # ---------------- STACK ----------------
    def draw_stack(self):
        nodes = self.stack.display()
        x, y = 200, 100

        for i, val in enumerate(reversed(nodes)):
            self.canvas.create_rectangle(x, y, x+100, y+40, fill="orange")
            self.canvas.create_text(x+50, y+20, text=val)

            if i == 0:
                self.canvas.create_text(x+120, y+20, text="TOP")

            y += 50

    def animate_stack_push(self, value):
        for y in range(0, 100, 10):
            self.canvas.delete("all")
            self.canvas.create_text(200, y, text=value)
            self.root.update()
            time.sleep(0.02)

    def animate_stack_pop(self):
        for y in range(100, 0, -10):
            self.canvas.delete("all")
            self.canvas.create_text(200, y, text="POP")
            self.root.update()
            time.sleep(0.02)

    def draw_avl(self, node, x, y, offset):
        if not node:
            return

        bf = self.avl.get_balance(node)
        h = node.height

        color = "#66BB6A" if abs(bf) <= 1 else "#EF5350"

    # Node circle
        self.canvas.create_oval(x-25, y-25, x+25, y+25, fill=color)
        self.canvas.create_text(x, y-5, text=node.value, font=("Arial", 12, "bold"))

    # Show height & balance factor
        self.canvas.create_text(x, y+10, text=f"H:{h} BF:{bf}", font=("Arial", 8))

    # Left child
        if node.left:
            self.canvas.create_line(x, y, x-offset, y+80, arrow=tk.LAST)
            self.draw_avl(node.left, x-offset, y+80, offset/1.7)

    # Right child
        if node.right:
            self.canvas.create_line(x, y, x+offset, y+80, arrow=tk.LAST)
            self.draw_avl(node.right, x+offset, y+80, offset/1.7)
    def animate_avl(self, rotation):
        if not rotation:
            return

        self.canvas.delete("all")

        text = f"Rotation: {rotation}"

        color_map = {
            "LL": "#42A5F5",
            "RR": "#AB47BC",
            "LR": "#FFA726",
            "RL": "#EF5350"
        }

        color = color_map.get(rotation, "black")

        self.canvas.create_text(600, 200,
                                text=text,
                                font=("Arial", 28, "bold"),
                                fill=color)

        self.root.update()
        time.sleep(1)
    # ---------------- QUEUE ----------------
    def draw_queue(self):
        nodes = self.queue.display()
        x, y = 100, 200

        for i, val in enumerate(nodes):
            self.canvas.create_rectangle(x, y, x+80, y+40, fill="lightgreen")
            self.canvas.create_text(x+40, y+20, text=val)

            if i == 0:
                self.canvas.create_text(x+40, y-10, text="FRONT")
            if i == len(nodes)-1:
                self.canvas.create_text(x+40, y+55, text="REAR")

            x += 90

    def animate_queue_enqueue(self, value):
        for x in range(0, 100, 10):
            self.canvas.delete("all")
            self.canvas.create_text(x, 200, text=value)
            self.root.update()
            time.sleep(0.02)

    def animate_queue_dequeue(self):
        for x in range(100, 0, -10):
            self.canvas.delete("all")
            self.canvas.create_text(x, 200, text="DEQ")
            self.root.update()
            time.sleep(0.02)

    # ---------------- LINKED LIST ----------------
    def draw_ll(self):
        nodes = self.ll.display()
        x, y = 50, 300

        for i, val in enumerate(nodes):
            self.canvas.create_rectangle(x, y, x+60, y+40, fill="cyan")
            self.canvas.create_text(x+30, y+20, text=val)

            if i < len(nodes)-1:
                self.canvas.create_line(x+60, y+20, x+90, y+20, arrow=tk.LAST)

            x += 90

    # ---------------- GRAPH ----------------
    def draw_graph(self):
        self.positions = {}
        g = self.graph.display()
        nodes = list(g.keys())

        cx, cy, r = 600, 300, 200

        for i, node in enumerate(nodes):
            angle = 2*math.pi*i/len(nodes)
            self.positions[node] = (cx + r*math.cos(angle), cy + r*math.sin(angle))

        for u in g:
            for v in g[u]:
                self.canvas.create_line(*self.positions[u], *self.positions[v])

        for node, (x, y) in self.positions.items():
            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill="cyan")
            self.canvas.create_text(x, y, text=node)

    # ---------------- BFS ANIMATION ----------------
    def run_bfs(self):
        g = self.graph.display()
        start = self.e1.get().upper()

        visited = set()
        q = [start]
        if start not in g:
            messagebox.showerror("Error", "Start node not found")
            return
        while q:
            node = q.pop(0)
            

            if node not in visited:
                visited.add(node)

                self.draw_graph()

                x, y = self.positions[node]
                self.canvas.create_oval(x-20, y-20, x+20, y+20, fill="yellow")

                self.root.update()
                time.sleep(0.5)

                for nb in g[node]:
                    if nb not in visited:
                        q.append(nb)
    # ---------------- BRUTE FORCE STRING MATCHING ----------------
    def animate_bruteforce(self, text, pattern):
        self.canvas.delete("all")

        if not text or not pattern:
            self.canvas.create_text(600, 100, text="Enter Text and Pattern",
                                    font=("Arial", 14), fill="red")
            return

        n = len(text)
        m = len(pattern)

        comparisons = 0
        shifts = 0

    # ---- DRAW TEXT ----
        self.canvas.create_text(100, 50, text="TEXT", font=("Arial", 12, "bold"))

        for i, ch in enumerate(text):
            x = 150 + i * 40
            self.canvas.create_rectangle(x, 70, x+35, 100, fill="#64B5F6")
            self.canvas.create_text(x+17, 85, text=ch)

        # index
            self.canvas.create_text(x+17, 110, text=i, font=("Arial", 8))

    # ---- MATCHING PROCESS ----
        for i in range(n - m + 1):
            shifts += 1
            y = 150 + i * 60

            self.canvas.create_text(80, y+20,
                                    text=f"Shift {i}",
                                    font=("Arial", 10, "bold"))

            match = True

            for j in range(m):
                x = 150 + (i + j) * 40

                comparisons += 1

                if text[i + j] == pattern[j]:
                    color = "green"
                else:
                    color = "red"
                    match = False

            # draw pattern char
                self.canvas.create_rectangle(x, y, x+35, y+30, fill=color)
                self.canvas.create_text(x+17, y+15, text=pattern[j])

                self.root.update()
                time.sleep(0.3)

                if not match:
                    break

            if match:
                self.canvas.create_text(600, y+15,
                                        text=f"Match at Index {i}",
                                        fill="green",
                                        font=("Arial", 12, "bold"))

    # ---- FINAL STATS ----
        self.canvas.create_text(600, 700,
                                text=f"Total Comparisons: {comparisons}",
                                font=("Arial", 12, "bold"),
                                fill="blue")

        self.canvas.create_text(600, 730,
                                text=f"Total Shifts: {shifts}",
                                font=("Arial", 12, "bold"),
                                fill="purple")

# MAIN
if __name__ == "__main__":
    root = tk.Tk()
    app = DSAVisualizer(root)
    root.mainloop()