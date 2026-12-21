class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        n=len(nums)
        ans=[0]*(n*2)
        i=0
        for num in nums:
            ans[i]=ans[i+n]=num
            i+=1
        return ans
        