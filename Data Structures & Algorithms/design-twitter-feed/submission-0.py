
import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.timestamp = 0
        self.tweetIds = defaultdict(list)
        self.followings = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetIds[userId].append((self.timestamp, tweetId))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> List[int]:

        users = self.followings[userId] | {userId}

        heap = []

        for user in users:
            tweets = self.tweetIds[user]

            if tweets:
                index = len(tweets) - 1
                timestamp, tweetId = tweets[index]

                heap.append((-timestamp, tweetId, user, index))

        heapq.heapify(heap)

        result = []

        while heap and len(result) < 10:

            timestamp, tweetId, user, index = heapq.heappop(heap)

            result.append(tweetId)

            if index > 0:
                index -= 1

                prev_time, prev_tweet = self.tweetIds[user][index]

                heapq.heappush(
                    heap,
                    (-prev_time, prev_tweet, user, index)
                )

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followings[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followings[followerId].discard(followeeId)
