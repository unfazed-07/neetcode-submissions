class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}

        for num in nums:
            if num not in res:
                res[num] = res.get("nums", 0) + 1
            else:
                res[num]+=1
            
        d = dict(sorted(res.items(), key = lambda x: x[1], reverse = True))

        ans = []

        return list(d.keys())[:k]