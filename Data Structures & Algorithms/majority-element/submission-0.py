class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dictionary = {}
        for i in nums:
            dictionary[i]=1+dictionary.get(i,0)
            if dictionary[i]>(len(nums)/2):
                return i


        