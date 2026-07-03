from collections import deque

stack_container = deque()

stack_container.append(5)
stack_container.append(10)
stack_container.append(15)
stack_container.append(20)

print("Original Stack:", stack_container)

rem = stack_container.pop()

print("Removed Element:", rem)
print("Updated Stack:", stack_container)