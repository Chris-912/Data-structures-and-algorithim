class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def update_height(self, node):
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

    def right_rotate(self, y):
        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        self.update_height(y)
        self.update_height(x)
        return x

    def left_rotate(self, x):
        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        self.update_height(x)
        self.update_height(y)
        return y

    def insert(self, node, key):
        if not node:
            return Node(key)
        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)
        else:
            return node

        self.update_height(node)
        balance = self.get_balance(node)

        # Left-Left
        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)

        # Right-Right
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)

        # Left-Right
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Right-Left
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def inorder(self, node):
        if not node:
            return []
        return self.inorder(node.left) + [node.key] + self.inorder(node.right)


if __name__ == "__main__":
    avl = AVLTree()
    root = None

    initial_elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]
    for item in initial_elements:
        root = avl.insert(root, item)

    print("Initial root:", root.key)
    print("Initial in-order:", avl.inorder(root))

    root = avl.insert(root, 44)
    print("Root after inserting 44:", root.key)
    print("In-order after inserting 44:", avl.inorder(root))
