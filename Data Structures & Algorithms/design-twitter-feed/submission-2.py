import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.post = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.post[userId].append((self.time, tweetId))
        
    def getNewsFeed(self, userId: int) -> List[int]:
        feeds = []
        for uid in set([userId] + list(self.following[userId])):
            for val in self.post[uid]:
                feeds.append(val)
        return [tweet for _, tweet in heapq.nlargest(10,feeds)]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following and followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
