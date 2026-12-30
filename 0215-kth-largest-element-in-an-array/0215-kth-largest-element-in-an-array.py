class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # no sorting
        # kth largest: heap w size k
        # keep large value: normal heap
        # heapify? no, we keep heap size k, heapushpop
        heapmin_capped = []
        for num in nums:
            if len(heapmin_capped) < k:
                heapq.heappush(heapmin_capped, num)
            else:
                heapq.heappushpop(heapmin_capped, num)
        
        return heapmin_capped[0]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna