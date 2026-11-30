
class MyCircularQueue:

    def __init__(self, k):
        self.queue = [0] * (k + 1)
        self.front = 0
        self.rear = 0
        self.size = k + 1

    def enQueue(self, value):
        if self.isFull():
            return False

        self.queue[self.rear] = value
        self.rear = (self.rear + 1) % self.size
        return True

    def deQueue(self):
        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.size
        return True

    def Front(self):
        if self.isEmpty():
            return -1
        return self.queue[self.front]

    def Rear(self):
        if self.isEmpty():
            return -1
        return self.queue[(self.rear - 1) % self.size]

    def isEmpty(self):
        return self.front == self.rear

    def isFull(self):
        return (self.rear + 1) % self.size == self.front
