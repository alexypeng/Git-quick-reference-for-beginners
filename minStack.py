class MinStack(object):
    def __init__(self):
        self.stack = []
        
    def pop(self):
        if self.stack:
            self.stack.pop()   
    
    def top(self):
        if self.stack:
            return self.stack[-1][0]
        return None
    
    def getMin(self):
        if self.stack:
            return self.stack[-1][1]
        return None
    
    def push(self, val):
        minVal = self.getMin()
        if minVal == None or val < minVal:
            minVal = val
        self.stack.append((val, minVal))