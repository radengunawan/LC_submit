class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        h = []
        for x,y in points:
            heapq.heappush(h,[-(x*x+y*y), [x,y]])
            if len(h) > k:
                heapq.heappop(h)
        
        return [b for _,b in h]

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna