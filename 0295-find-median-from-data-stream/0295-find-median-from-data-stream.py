class MedianFinder:

    def __init__(self):
        self.heap_small = [] # MAX Heap (KICK MAX), keep small, push negative, pop negative 
        self.heap_large = [] # MIN Heap (KICK MIN), keep large, push normal, pop normal
        
    def addNum(self, num: int) -> None:
        # insert first, rebalance later
        if self.heap_large and num > self.heap_large[0]:
            heapq.heappush(self.heap_large, num)
        else:
            heapq.heappush(self.heap_small, -num)
        
        # rebalance step
        if len(self.heap_small) > len(self.heap_large) + 1:
            val = -heapq.heappop(self.heap_small)
            heapq.heappush(self.heap_large,val)
        if len(self.heap_large) > len(self.heap_small) + 1:
            val = heapq.heappop(self.heap_large)
            heapq.heappush(self.heap_small, -val)  

    def findMedian(self) -> float:
        if len(self.heap_small) > len(self.heap_large):
            return -self.heap_small[0]
        elif len(self.heap_small) < len(self.heap_large):
            return self.heap_large[0]
        else:
            return (-self.heap_small[0] + self.heap_large[0])/2.0
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna