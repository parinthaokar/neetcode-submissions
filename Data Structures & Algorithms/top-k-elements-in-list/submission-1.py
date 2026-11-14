class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for items in nums:
            count[items] = count.get(items, 0) + 1
        return sorted(count.keys(), key = count.get, reverse = True)[:k]