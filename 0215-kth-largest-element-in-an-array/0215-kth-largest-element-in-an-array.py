class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # return kth largest: keep big inside
        # capped heap
        h = []
        for num in nums:
            heapq.heappush(h,num)
            if len(h) > k:
                heapq.heappop(h)
        
        return h[0]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna