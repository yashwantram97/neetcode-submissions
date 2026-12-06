class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = l + (r - l) // 2

            if target - nums[mid] > 0:
                l = mid + 1
            elif target - nums[mid] < 0:
                r = mid - 1
            else:
                return mid
        
        return -1