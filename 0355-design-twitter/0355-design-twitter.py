class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = {}
        self.following = {}

    def postTweet(self, userId, tweetId):
        self.time += 1
        self.tweets.setdefault(userId, []).append((self.time, tweetId))

    def getNewsFeed(self, userId):
        import heapq

        users = self.following.get(userId, set()) | {userId}
        tweets = []

        for uid in users:
            tweets.extend(self.tweets.get(uid, []))

        tweets.sort(reverse=True)

        return [tweetId for time, tweetId in tweets[:10]]

    def follow(self, followerId, followeeId):
        if followerId != followeeId:
            self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.following.get(followerId, set()).discard(followeeId)