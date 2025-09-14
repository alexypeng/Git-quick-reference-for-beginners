class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BSTIterator(object):
    def __init__(self, root):
        self.stack = list()
        self.pushAll(root)
        
    def hasNext(self):
        return self.stack
    
    def next(self):
        temp = self.stack.pop()
        self.pushAll(temp.right)
        return temp.val
        
    def pushAll(self, node):
        while node:
            self.stack.append(node)
            node = node.left
    
    
        