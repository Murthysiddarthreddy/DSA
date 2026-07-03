class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None


tree = BinaryTree()

# Create the tree
tree.root = Node(10)
tree.root.left = Node(5)
tree.root.right = Node(15)

# Display the nodes
print("Root Node:", tree.root.data)
print("Left Child:", tree.root.left.data)
print("Right Child:", tree.root.right.data)