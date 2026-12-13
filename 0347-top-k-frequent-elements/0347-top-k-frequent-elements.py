class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Recog: top k frequent: keep best k by count. min heap w size k
        # return the heap w size k

        counts = Counter(nums)
        h = []
        for number, frequency in counts.items():
            heapq.heappush(h,(frequency, number))
            if len(h) > k:
                heapq.heappop(h)
        
        return [number for frequency, number in h]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna