#merge sort

class Solution:
    def merge(self,left,right):
        result=[]
        i=j=0
        while i<len(right) and j<len(left):
            if left[j]<right[i]:
                result.append(left[j])
                j+=1
            else:
                result.append(right[i])
                i+=1
        result.extend(left[j:])
        result.extend(right[i:])
        return result

    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums)<=1:
            return nums
        mid = len(nums)//2
        right = nums[:mid]
        left = nums[mid:]

        left_sorted = self.sortArray(left)
        right_sorted = self.sortArray(right)

        return self.merge(left_sorted,right_sorted)
        