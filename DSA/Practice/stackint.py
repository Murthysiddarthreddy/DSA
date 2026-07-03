from collections import deque
stack_container = deque()

stack_container.append(5)
stack_container.append(10)
stack_container.append(15)
stack_container.append(20)


for i in reversed (stack_container):
    print(i)
print("stack after reverse",stack_container)