class Node:  
    def __init__(self,data): 
        self.data=data   
        self.ref=None 
        
class LinkedList:
    def __init__(self,data):
        self.head=None
    def insert_begining(self,data):
        new_node=Node(data)
        new_node.ref = self.head
        self.head = new_node
            
    def del_between(self, prev):
        prev.ref==prev.ref.ref
        prev.ref.ref=None