class Solution:
    def isPalindrome(self, s: str) -> bool:
        # two pointer method, compare each side, move both inward
        # skip non alpha char, like space, special char, etc
        L, R = 0, len(s) - 1

        # outer rule
        while L < R:
            # skip non alpha char for left pointer
            while L < R and not self.isAlpha(s[L]):
                L +=1
            while L < R and not self.isAlpha(s[R]):
                R -=1
            if s[L].lower() != s[R].lower():
                return False
            L +=1; R-=1
        
        return True
    
    # helper function
    def isAlpha (self, the_char):
        return (ord('A') <= ord(the_char) <= ord ('Z') or
                ord('a') <= ord(the_char) <= ord ('z') or
                ord('0') <= ord(the_char) <= ord ('9')
        )
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna