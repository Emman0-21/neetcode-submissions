class Solution:
    def findMin(self, nums: List[int]) -> int:

        first = 0
        last = len(nums) - 1
        minElement = nums[0]
        

        while first <= last:
            if nums[first] < nums[last]:
                minElement = min(minElement, nums[first])
                break;
            
            middle = (first + last) // 2
            minElement = min(minElement, nums[middle])

            if nums[middle] >= nums[first]:
                first = middle + 1
            else:
                last = middle - 1

        return minElement
