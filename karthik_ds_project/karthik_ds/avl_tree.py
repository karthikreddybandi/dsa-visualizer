class AVLNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, y):
        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    # ✅ FIXED INSERT
    def insert(self, root, key):
        # Step 1: Normal BST insert
        if not root:
            return AVLNode(key), None

        if key < root.value:
            root.left, rotation = self.insert(root.left, key)
        else:
            root.right, rotation = self.insert(root.right, key)

        # Step 2: Update height
        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        # Step 3: Get balance
        balance = self.get_balance(root)

        # Step 4: Rotations
        # LL
        if balance > 1 and key < root.left.value:
            return self.right_rotate(root), "LL"

        # RR
        if balance < -1 and key > root.right.value:
            return self.left_rotate(root), "RR"

        # LR
        if balance > 1 and key > root.left.value:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root), "LR"

        # RL
        if balance < -1 and key < root.right.value:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root), "RL"

        return root, None