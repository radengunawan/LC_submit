class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # closest = smallest = max heap w size k
        # heapify? no
        maxheap = []
        for x,y in points:
            if len(maxheap) < k:
                heapq.heappush(maxheap,(-(x**2+y**2),x,y))
            else:
                heapq.heappushpop(maxheap,(-(x**2+y**2),x,y))
        
        return [[x,y] for _,x,y in maxheap]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna