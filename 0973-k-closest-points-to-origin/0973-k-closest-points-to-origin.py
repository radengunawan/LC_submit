class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # return k closest / smallest distance to origin: max heap
        # capped k-sized heap, kick biggest
        h_max = []

        for x,y in points:
            heapq.heappush(h_max,(-(x**2+y**2),x,y))
            if len(h_max) > k:
                heapq.heappop(h_max)
        
        return [[x,y] for d,x,y in h_max] 

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna