class Twitter():
    def __init__(self):
        self.tweetMap = defaultdict(list)
        self.userToFollowing = defaultdict(set)
        self.count
        
    def follow(self, followerId, followeeId):
        self.userToFollowing[followerId].append(followeeId)
    
    def unfollow(self, followerId, followeeId):
        if followeeId in self.userToFollowing[followerId]:
            return
        self.userToFollowing[followerId].remove(followeeId)
        
    def postTweet(self, userId, tweetId):
        self.tweetMap[userId].append([self.count, tweetId])
        self.count -= 1
    
    def getNewsFeed(self, userId):
        res = []
        minHeap = []
        
        for followeeId in self.userToFollowing[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId] - 1)
                count, tweetId = self.tweetMap[followeeId][index]
                minHeap.append([count, tweetId, followeeId, index - 1])
        heapq.heapify(minHeap)
        
        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            count, tweetId = self.tweetMap[followeeId][index]