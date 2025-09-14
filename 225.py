class MyStack(object):
    def __init__(self):
        self.queue = list()
        
    def push(self, x):
        self.queue.append(x)
        
    def pop(self):
        return self.queue.pop()
        
    def top(self):
        return self.queue[-1]
    
    def empty(self):
        return not self.queue