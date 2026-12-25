class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.h_min = []
        for num in nums:
            self.add(num)    

    def add(self, val: int) -> int:
        heapq.heappush(self.h_min, val)
        if len(self.h_min) > self.k:
            heapq.heappop(self.h_min)
        return self.h_min[0]
        
# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna