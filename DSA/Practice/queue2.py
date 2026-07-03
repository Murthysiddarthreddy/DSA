from collections import deque

queue = deque()

queue.append(5)
queue.append(10)
queue.append(15)
queue.append(20)

print("Original Queue:", queue)

removed = queue.popleft()

print("Removed Element:", removed)
print("Updated Queue:", queue)