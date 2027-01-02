class Solution:
    def isPalindrome(self, s: str) -> bool:
        # two pointer method, put at both end
        L, R = 0, len(s) - 1

        while L < R:
            # left pointer concern, if meet non alpha, move right
            while L < R and not self.isAlpha(s[L]):
                L +=1
            # right pointer concern, if meet non alpha, move inward/left
            while L < R and not self.isAlpha(s[R]):
                R-=1
            
            # check the opposite ends
            if s[L].lower() != s[R].lower():
                return False
            
            # keep move inward
            L+=1; R-=1
        
        return True # while L < R finished

    def isAlpha(self, mychar):
        return ( ord('a')<= ord(mychar) <= ord('z') or
                 ord('A')<= ord(mychar) <= ord('Z') or
                 ord('0')<= ord(mychar) <= ord('9')
        )
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna