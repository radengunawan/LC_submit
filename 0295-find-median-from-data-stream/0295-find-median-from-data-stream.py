class MedianFinder:
    def __init__(self):
        self.lo = []
        self.hi = []
        
    def addNum(self, num: int) -> None:
        # push into hi, then move hi's smallest to lo
        heapq.heappush(self.lo, -heapq.heappushpop(self.hi, num))
        # rebalance so hi is never smaller than lo
        if len(self.lo) > len(self.hi):
            heapq.heappush(self.hi, -heapq.heappop(self.lo))      

    def findMedian(self) -> float:
        if len(self.lo) < len(self.hi):
            return self.hi[0]
        return (-self.lo[0] + self.hi[0]) / 2
        
# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna