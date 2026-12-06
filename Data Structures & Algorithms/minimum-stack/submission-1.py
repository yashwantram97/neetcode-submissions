class MinStack:

    def __init__(self):
        self.stack = []
        self.minTrack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minTrack:
            if val <= self.minTrack[-1]:
                self.minTrack.append(val)
        else:
            self.minTrack.append(val)

    def pop(self) -> None:
        val = self.stack.pop()
        if val == self.minTrack[-1]:
            self.minTrack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minTrack[-1]
        
