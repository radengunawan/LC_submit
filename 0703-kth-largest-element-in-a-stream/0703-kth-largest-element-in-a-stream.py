class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap_normal = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap_normal, val)
        if len(self.heap_normal) > self.k:
            heapq.heappop(self.heap_normal)
        return self.heap_normal[0]
        
# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna