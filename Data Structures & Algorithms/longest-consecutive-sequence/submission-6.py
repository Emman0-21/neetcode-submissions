class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        if len(nums) == 0:
            return 0

        nums.sort()
        count = 1
        longest = 1
        seen = set()
        res = []

        for num in nums:
            if num not in seen:
                seen.add(num)
                res.append(num)
            

        for i in range(len(res)-1):
            if res[i+1] - res[i] == 1:
                count += 1
                longest = max(longest, count)
            else:
                count = 1

        return longest