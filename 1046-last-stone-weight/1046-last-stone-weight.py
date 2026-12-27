class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        # pop 2 heaviest: maxheap
        # heapify all at the beginning, no push pop
        # only repush if y-x not zero

        maxheap = [-s for s in stones]
        heapq.heapify(maxheap)

        while len(maxheap) > 1:
            y = -heapq.heappop(maxheap)
            x = -heapq.heappop(maxheap)
            z = y-x
            if z:
                heapq.heappush(maxheap,-z)

        return -maxheap[0] if maxheap else 0
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna