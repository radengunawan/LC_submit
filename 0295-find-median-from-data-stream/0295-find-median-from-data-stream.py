class MedianFinder:
    def __init__(self):
        self.lo = []  # max-heap (negated): lower half
        self.hi = []  # min-heap: upper half

    def addNum(self, num):
        # pass through lo, and send lo's largest to hi
        heappush(self.hi, -heappushpop(self.lo, -num))
        # keep lo equal in size to hi, or one larger
        if len(self.hi) > len(self.lo):
            heappush(self.lo, -heappop(self.hi))

    def findMedian(self):
        if len(self.lo) > len(self.hi):
            return -self.lo[0]
        return (-self.lo[0] + self.hi[0]) / 2

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna