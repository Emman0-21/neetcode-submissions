class Solution:
    def search(self, nums: List[int], target: int) -> int:
        first = 0
        last = len(nums) - 1
        

        while first <= last:
            middle = (first + last) // 2
            if nums[middle] == target:
                return middle
            
            if nums[first] <= nums[middle]:
                if target > nums[middle] or target < nums[first]:
                    first = middle + 1
                else:
                    last = middle - 1
            else:
                if target < nums[middle] or target > nums[last]:
                    last = middle - 1
                else:
                    first = middle + 1

        return -1

