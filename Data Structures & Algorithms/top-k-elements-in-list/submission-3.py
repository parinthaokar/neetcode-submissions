class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_dict = {}
        
        for num in nums:
            my_dict[num] = my_dict.get(num,0) + 1
        sorted_join = sorted(my_dict, key = my_dict.get, reverse = True)
            
        return sorted_join[:k]

            # 1. count how many times each number appears (dictionary: number -> count)
# 2. sort the numbers by their count, biggest first, and return the first k