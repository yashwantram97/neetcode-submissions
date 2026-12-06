class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0 for _ in range(len(nums))]
        suffix = [0 for _ in range(len(nums))]
        result = []

        prefix_prod = 1
        suffix_prod = 1
        for i in range(len(nums)):
            prefix_index = i
            suffix_index = len(nums) - 1 - i

            prefix_prod *= nums[prefix_index]
            suffix_prod *= nums[suffix_index]

            prefix[prefix_index]=prefix_prod
            suffix[suffix_index]=suffix_prod

        print(prefix)
        print(suffix)

        for i in range(len(nums)):
            if i == 0:
                result.append(suffix[1])
                continue
            if i == len(nums) - 1:
                result.append(prefix[len(nums)-2])
                continue
            
            result.append(prefix[i-1] * suffix[i+1])
        
        return result