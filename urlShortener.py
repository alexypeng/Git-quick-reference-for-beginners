class Solution():
    def __init__(self):
        self.urlMap = {}
        self.counter = 0
        
    def encode(self, longUrl):
        tinyUrl = "http://tinyurl.com/" + str(self.counter)
        self.urlMap[tinyUrl] = longUrl
        self.counter += 1
        return tinyUrl
    
    def decode(self, shortUrl):
        return self.urlMap[shortUrl]