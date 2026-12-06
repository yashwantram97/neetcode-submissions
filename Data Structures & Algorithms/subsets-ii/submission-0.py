class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []

        def subsetsWithoutDup(index,ls):
            res.append(ls.copy())

            for i in range(index,len(nums)):
                if i > index and nums[i] == nums[i-1]: continue

                ls.append(nums[i])
                subsetsWithoutDup(i+1,ls)
                ls.pop()


        subsetsWithoutDup(0,[])
        return res