class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #check numbers in array
        # check if num more than one 
        #retrhn tru of false
        # ANY VALUE

        set_nums = set(nums)

        if len(nums) == len(set_nums):
            return False
        else:
            return True

