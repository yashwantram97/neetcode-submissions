class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        maps = defaultdict(bool)
        for i in range(len(nums)):
            maps[i] = False
        
        res = []
        def permutation(ls,maps):
            if len(ls) >= len(nums):
                res.append(ls.copy())
                return
            
            for i in range(0,len(nums)):
                if maps[i]: continue

                ls.append(nums[i])
                maps[i] = True
                permutation(ls, maps)
                ls.pop()
                maps[i] = False
        
        permutation([],maps)
        return res