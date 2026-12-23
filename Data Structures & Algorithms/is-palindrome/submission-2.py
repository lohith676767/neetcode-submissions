class Solution:
    
    def isPalindrome(self, s: str) -> bool:
        i=0
        n = len(s)
        diff=0
        while 2 * i + abs(diff) < n - 1:
            left = i + max(diff, 0)
            right = n - 1 - i + min(diff, 0)

            if not s[left].isalnum():
                if diff < 0:  
                    i += 1
                diff += 1
            elif not s[right].isalnum():
                if diff > 0:   
                    i += 1
                diff -= 1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                i += 1

        return True


        