class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        lisst = [[] for i in range(len(nums)+1)]

        for elem in nums:
            freq[elem] = freq.get(elem, 0) + 1

        for n, c in freq.items():
            lisst[c].append(n)
        res = []
        for i in range(len(lisst)-1, 0, -1):
            for n in lisst[i]:
                res.append(n)
                if len(res) == k:
                    return res
