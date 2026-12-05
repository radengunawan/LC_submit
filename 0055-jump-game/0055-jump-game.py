class Solution:
    def canJump(self, nums: List[int]) -> bool:
        N = len(nums)
        cache = [None]*N

        def dfs(i):
            if i == N - 1:
                return True
            if cache[i] is not None:
                return cache[i]

            end = min(N - 1, i + nums[i])
            for j in range(end, i, -1):
                if dfs(j):
                    cache[j] = True
                    return True
            
            cache[i] = False 
            return False

        return dfs(0)



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna