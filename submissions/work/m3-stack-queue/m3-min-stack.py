class MinStack:
    def __init__(self):
        self.stack = []  # Each entry is (value, minimum_so_far)

    def push(self, val):
        minimum = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, minimum))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def getMin(self):
        return self.stack[-1][1]


stack = MinStack()
stack.push(-2)
stack.push(0)
stack.push(-3)

print(stack.getMin())  # -3
stack.pop()
print(stack.top())     # 0
print(stack.getMin())  # -2
