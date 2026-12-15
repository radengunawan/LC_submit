from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq_table = Counter(nums)
        heap_min = []

        for number, frequency in freq_table.items():
            heapq.heappush(heap_min, (frequency, number))
            if len(heap_min) > k:
                heapq.heappop(heap_min)
        
        return [number for freq, number in heap_min]
   

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna