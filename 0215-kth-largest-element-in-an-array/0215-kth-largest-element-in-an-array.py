class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # kth largest from array, no sorting
        # heap, keep largest: normal heap, push positive, pop positive
        # heapify? no, heap with k-sized

        h_normal = []
        for num in nums:
            heapq.heappush(h_normal, num)
            if len(h_normal) > k:
                heapq.heappop(h_normal)
        
        return h_normal[0]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna