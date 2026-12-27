class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:

        # return k smallest points to origin
        # maxheap, pop the max
        # no heapify, do pushpop to maxheap capped with size k

        maxheap = []

        for x,y in points:
            heapq.heappush(maxheap,(-(x*x+y*y),x,y))
            if len(maxheap) > k:
                heapq.heappop(maxheap)
        
        return [[x,y] for _, x, y in maxheap]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna