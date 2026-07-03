graph = {
    'A': ['B','E'],
    'B': ['C','D'],
    'C': ['B'],
    'D': ['A','C'],
    'E': ['B','C']
    }

print(graph)


matrix = [

  [0, 1, 0, 0, 1],  
  [0, 0, 1, 1, 0],  
  [0, 1, 0, 0, 0],  
  [1, 0, 1, 0, 0],  
  [0, 1, 1, 0, 0]   
]
for row in matrix:
    print(row)