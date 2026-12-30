class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # pick 2 heaviest / largest to be kicked: max-heap
        # heapify? yes
        heapmax = [-s for s in stones]
        heapq.heapify(heapmax)

        while len(heapmax) > 1:
            y = -heapq.heappop(heapmax)
            x = -heapq.heappop(heapmax)
            
            if y-x:
                heapq.heappush(heapmax, -(y-x))
        
        return -heapmax[0] if heapmax else 0

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna