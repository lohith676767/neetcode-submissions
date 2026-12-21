class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numset = {}
        for i in range(len(nums)):

            if (target-nums[i]) in numset:
                return [numset[target-nums[i]],i]
            numset[nums[i]]=i

        