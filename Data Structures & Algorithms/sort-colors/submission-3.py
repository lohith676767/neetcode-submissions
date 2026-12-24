class Solution:
    def sortColors(self, nums: List[int]) -> None:
        i = 0
        mid = 0
        j = len(nums)-1
        while mid<= j:

            if nums[mid]==0:
                nums[mid],nums[i]=nums[i],nums[mid]
                i +=1
                mid+=1

            elif nums[mid] == 1:
                mid+=1

            else:
                nums[j],nums[mid]=nums[mid],nums[j]
                j-=1
        

        