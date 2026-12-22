#bubble sort
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n=len(nums)
        swapped = False
        for j in range(len(nums)):
         for i in range(len(nums)-1):
            if(nums[i+1]<nums[i]):
                nums[i],nums[i+1]=nums[i+1],nums[i]
                swapped = True
         if not swapped:
            break
        return nums