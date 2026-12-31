class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combo = []

        self.total = 0

        def dfs(i):
            if i >= len(nums):
                return
            if self.total > target:
                return
            if self.total == target:
                res.append(combo.copy())
                return
            
            combo.append(nums[i])
            self.total += nums[i]
            dfs(i)

            self.total -= combo.pop()
            dfs(i+1)
        dfs(0)
        return res