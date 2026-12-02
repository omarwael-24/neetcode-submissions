class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq= dict.fromkeys(nums, 0)
        
        for i in nums:
            freq[i] +=1
        return sorted(freq, key=freq.get, reverse=True)[:k]
    