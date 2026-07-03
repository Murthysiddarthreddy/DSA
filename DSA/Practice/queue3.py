from collections import deque

queue = deque()

queue.append(5)
queue.append(10)
queue.append(15)
queue.append(20)

print("elements in removal order:")

for i in queue:
    print(i)