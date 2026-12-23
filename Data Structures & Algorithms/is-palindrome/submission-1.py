class Solution:
    def clean(self,s:str)-> str:
        w =0
        chars = list(s)
        for r in range(len(chars)):
            if chars[r].isalnum():
                chars[w]=chars[r]
                w+=1
        return ("".join(chars[:w])).lower()
    
    def reverse(self,s:str)->str:
        chars = list(s)
        for i in range(len(chars)//2):
            chars[i],chars[len(chars)-1-i]=chars[len(chars)-1-i],chars[i]
        
        return "".join(chars)

    def isPalindrome(self, s: str) -> bool:
        reverseclean = self.reverse(s)
        reverseclean = self.clean(reverseclean)
        s = self.clean(s)
        return reverseclean == s

        