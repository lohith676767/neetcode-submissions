class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for i in nums:
            frequency[i]=1+frequency.get(i,0)
        result = sorted(frequency, key=frequency.get, reverse=True)
        
        return [num  for num in result[:k]]
        