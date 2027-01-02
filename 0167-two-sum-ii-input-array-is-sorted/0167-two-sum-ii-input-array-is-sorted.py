class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # two pointer method
        # already sorted
        # 1-based index, add +1 at return

        L, R = 0, len(numbers) - 1

        while L < R:
            current_sum = numbers[L] + numbers[R]
            if current_sum == target:
                return [L+1, R+1]
            elif current_sum > target: # too large, move right pointer inward
                R -=1
            elif current_sum < target: # too small, choose larger left
                L +=1
        
        return []
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna