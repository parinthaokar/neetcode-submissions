class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_dict = {}

        for item in nums:
             my_dict[item] = my_dict.get(item, 0) + 1

        return sorted(my_dict.keys(), key=my_dict.get, reverse=True)[:k]
