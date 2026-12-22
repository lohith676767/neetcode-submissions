class Solution:
    def merge(self,left,right):
        result = []
        i=j=0
        while i < len(right) and j< len(left):
            if left[j] <= right[i]:
                result.append(left[j])
                j+=1
            else:
                result.append(right[i])
                i+=1
        result.extend(left[j:])
        result.extend(right[i:])
        
        return result

    def sortColors(self, nums: List[int]) -> None:

        if len(nums) <= 1:
         return nums

        mid = len(nums)//2
        right = nums[mid:]
        left = nums[:mid]
        self.sortColors(right)
        self.sortColors(left)

        nums[:] = self.merge(left, right)
        
        