class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        # Put two pointers at opposite ends, then swap
        L, R = 0, len(s) - 1

        while L < R:
            # swap:
            s[L], s[R] = s[R], s[L]
            # move pointers inward:
            L +=1
            R -=1
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna