class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        h = []
        for x,y in points:
            dist = -(x*x + y*y)
            if len(h) < k:
                heapq.heappush(h, (dist, x,y))
            else:
                heapq.heappushpop(h, (dist, x,y))
        
        return [[x,y] for _,x,y in h]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna