class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1:
            return stones[0]

        # two heaviest stones: MAX-Heap
        max_heap = [-stone for stone in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            y = - heapq.heappop(max_heap)
            x = - heapq.heappop(max_heap)
            z = y - x
            if z > 0:
                heapq.heappush(max_heap, -z)
        
        return -max_heap[0] if max_heap else 0



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna