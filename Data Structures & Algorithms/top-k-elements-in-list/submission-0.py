class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}
        

        for i in range(len(nums)):
            if nums[i] not in res:
                res[nums[i]] = 0
            res[nums[i]] += 1
        
        top_k = sorted(res, key=res.get, reverse = True)[:k]
        return top_k