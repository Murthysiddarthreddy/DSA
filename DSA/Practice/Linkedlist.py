class Node:   # 
    def __init__(self,data): 
        self.data=data   
        self.ref=None 
        
class LinkedList:
    def __init__(self):
        self.head=None
        
    def insert_begining(self,data):
        new_node=Node(data)
        new_node.ref = self.head
        self.head = new_node
        
    def display(self):
        if self.head is None:
            print("Empty list")
        else:
            current = self.head
            while current:
                print(current.data, end=" ")
                current = current.ref
                
a=LinkedList()

a.insert_begining(50)
a.insert_begining(40)
a.insert_begining(30)
a.insert_begining(20)
a.insert_begining(10)
a.display()
