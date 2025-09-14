
class MyCircularQueue(object):
    def __init__(self, k):
        self.k = k
        self.queue = [0] * k
        self.front = 0
        self.back = -1
        self.size = 0
        
    def isFull(self):
        return self.k == self.size
    
    def isEmpty(self):
        return self.size == 0
    
    def front(self):
        if self.isEmpty():
            return -1
        return self.queue[self.front]
    
    def back(self):
        if self.isEmpty():
            return -1
        return self.queue[self.back]
    
    def enQueue(self, value):
        if self.isFull():
            return False