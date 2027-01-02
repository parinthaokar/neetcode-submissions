class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort the list so two pointer works
        # get variation of triplets that result to 0
        #[-4, -1, -1, 0, 1, 2]

        res = []

        sort_nums = sorted(nums)
        

        for i, a in enumerate(sort_nums):

            if a > 0:
                break

            if i > 0 and sort_nums[i - 1] == a:
                continue

            left = i + 1
            right = len(sort_nums) - 1

            while left < right:
                threeSum = a + sort_nums[left] + sort_nums[right]

                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else:
                    res.append([a,sort_nums[left],sort_nums[right]])
                    left += 1
                    right -= 1
                    while left < right:
                        if sort_nums[left -1 ] == sort_nums[left ]:
                            left += 1
                        else:
                            break
        return res


