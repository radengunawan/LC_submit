class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # always pop 2 heaviest stones: max heap: push negative, pop negative
        # heapify? yes, no need to cap heap size

        h_max = [-s for s in stones]
        heapq.heapify(h_max)

        while len(h_max) > 1:
            y = -heapq.heappop(h_max)
            x = -heapq.heappop(h_max)

            if (y-x):
                heapq.heappush(h_max, -(y-x))
        
        return -h_max[0] if h_max else 0
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna