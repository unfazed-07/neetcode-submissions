sys.setrecursionlimit(5000)
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sett = set()
        subset = []
        res = []
        n = len(nums)
        def dfs():
            if len(subset) == n:
                res.append(subset.copy())
                return 
            
            for i in range(n):
                if nums[i] not in sett:
                    subset.append(nums[i])
                    sett.add(nums[i])
                    dfs()
                    subset.pop()
                    sett.remove(nums[i])

        dfs()
        return res