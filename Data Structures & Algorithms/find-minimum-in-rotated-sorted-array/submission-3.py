class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]

        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = l + (r - l) // 2

            if nums[l] <= nums[mid] and nums[r] >= nums[mid]:
                return nums[l]
            elif nums[l] >= nums[mid] and nums[r] <= nums[mid]:
                return nums[r]

            if mid == 0 and nums[mid] < nums[mid + 1]:
                return nums[mid]
            elif mid == len(nums) - 1 and nums[mid] < nums[mid - 1]:
                return nums[mid]
            elif mid > 0 and mid < len(nums) - 1 and nums[mid] < nums[mid + 1] and nums[mid] < nums[mid - 1]:
                return nums[mid]

            if nums[mid] > nums[l]:
                l = mid + 1
            elif nums[mid]:
                r = mid - 1