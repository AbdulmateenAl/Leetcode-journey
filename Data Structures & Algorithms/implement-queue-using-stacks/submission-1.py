class MyQueue:

    def __init__(self):
        self.primary = []
        self.temp = []

    def push(self, x: int) -> None:
        for _ in range(len(self.primary)):
            self.temp.append(self.primary.pop())

        self.primary.append(x)

        for _ in range(len(self.temp)):
            self.primary.append(self.temp.pop())

    def pop(self) -> int:
        return self.primary.pop()

    def peek(self) -> int:
        return self.primary[-1]

    def empty(self) -> bool:
        return len(self.primary) == 0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()