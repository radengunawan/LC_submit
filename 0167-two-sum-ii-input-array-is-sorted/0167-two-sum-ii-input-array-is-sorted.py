class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # find two numbers add up to a target
        # return the indeces of the two numbers
        # 1-indexed array
        # from an array that is sorted non-decreasing order
        # constant extra space
        # two pointer method
        L, R = 0, len(numbers) - 1

        while L < R:
            curSum = numbers[L] + numbers[R]
            if curSum == target:
                return [L+1, R+1]
            elif curSum > target:
                R -= 1
            elif curSum < target:
                L +=1
        
        return []
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna