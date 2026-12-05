class Solution:
    def canJump(self, nums: List[int]) -> bool:
        N = len(nums)
        dp = [False] * N
        dp[-1] = True

        for i in range(N - 2, -1, -1):
            end = min(N-1, i + nums[i])
            
            for j in range(i + 1, end+1):
                if dp[j]:
                    dp[i] = True
                    break
        return dp[0]


        



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna