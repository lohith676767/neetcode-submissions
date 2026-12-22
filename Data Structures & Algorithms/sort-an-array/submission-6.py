#selection sort
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n=len(nums)
        for i in range(n):
            min_idx=i
            for j in range(1+i,n):
                if nums[j]<nums[min_idx]:
                    min_idx=j
            nums[i],nums[min_idx]=nums[min_idx],nums[i]
        return nums

