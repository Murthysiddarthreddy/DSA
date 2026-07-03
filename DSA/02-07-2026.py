class Node:
    def __init__(self, data):
        self.left = None
        self.right = None 
        self.data = data 


class TreeStructure:
    def createRoot(self,data):
        self.root = Node(data)
        
    def insertNode(self,data):
        self.new_node = Node(data)
        
        if self.root is None:
            self.root = self.new_node
            return

        current = self.root

        while True:
            if data < current.data:
                if current.left is None:
                    current.left = self.new_node
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = self.new_node
                    break
                current = current.right
    def order(self, root):
        if root:
            self.order(root.left)
            print(root.data, end=" ")
            self.order(root.right)