from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n_map = Counter(nums)
        sort = dict(sorted(n_map.items(), key=lambda item: item[1], reverse=True))
        return list(sort.keys())[0:k]
