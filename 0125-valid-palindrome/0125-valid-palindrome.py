class Solution:
    def isPalindrome(self, s: str) -> bool:
        L, R = 0, len(s) - 1

        while L < R:
            # Skipping non alphanum for left pointer
            while L < R and not self.isGood(s[L]):
                L +=1
            # Skipping non alphanum for right pointer
            while L < R and not self.isGood(s[R]):
                R -=1
            if s[L].lower() != s[R].lower():
                return False

            L+=1; R-=1

        return True


    def isGood(self, c:str) -> bool:
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna