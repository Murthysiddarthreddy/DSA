class Node:
    def __init__(self, data):
        self.data = data
        self.ref = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.ref:
            current = current.ref
        current.ref = new_node

    def insert_middle(self, data, prev):
        if prev is None:
            print("Previous node does not exist")
            return

        new_node = Node(data)
        new_node.ref = prev.ref
        prev.ref = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.ref
        print("None")


ll = LinkedList()

ll.insert_end(5)
ll.insert_end(10)
ll.insert_end(15)
ll.insert_end(20)

print("Original List:")
ll.display()

prev = ll.head.ref

ll.insert_middle(12, prev)

print("Updated List:")
ll.display()