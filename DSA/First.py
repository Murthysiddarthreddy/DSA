class Node:  
    def __init__(self,data): 
        self.data=data   
        self.ref=None 
        
class LinkedList:
    def __init__(self,data):
        self.head=None
        
def insert_new(self,data):
    new_node=Node(data)
    new_node.ref=self.head
    self.head=new_node
    
def insert_middle(self,data,prev):
    new_node =Node(data)
    new_node.ref= prev.ref
    prev.ref = new_node
    
def insert_end(self,data):
    new_node =Node(data)
    new_node.ref=None
    self.prev=new_node
    
    
    
    
    current=self.head
    while current.ref:   #to find node
        print(current.data)
    current =current.ref
    last=current
# using data value

    current = self.head
key = 30
while current:
    if current.data == key:
        print(current.data)
        
    current = current.ref
    

    """_Deletion_
    it will utilise the data when there is an empty node also so deletion in a data structure is we are deleting a whole node to decrease space complexity
    deletion is of three types 
    deletion at begining , deletion at end and deletion between nodes
    Deletion at begining it is completed using a 2line code: 
    head=node1.ref
    node1.ref=none
    
    """
# deletion in linked list deletion of node
class Node:  
    def __init__(self,data): 
        self.data=data   
        self.ref=None 
        
class LinkedList:
    def __init__(self,data):
        self.head=None
# def delete(self):
#     self.head = self.head.ref
#     self.head.ref=None
    
def del_start(self):
    del_node=self.head
    self.head=self.head.ref
    del_node.ref=None
def del_between(self, prev):
    prev.ref==prev.ref.ref
    prev.ref.ref=None
def del_end(self,prev):
    prev.ref = None
    current.ref = None
    while current.ref is not None:
        prev = current
        current = current.ref

    prev.ref = None
    current.ref = None
    