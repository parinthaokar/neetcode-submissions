class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort the list so two pointer works
        # get variation of triplets that result to 0
        #[-4, -1, -1, 0, 1, 2]

        sortednum = sorted(nums)

       

        result = []
        removed_dup = []

        for n in sortednum:
            left = sortednum.index(n) + 1
            right = len(sortednum) - 1
            while left < right:
                if n + sortednum[left] + sortednum[right] < 0:
                    left += 1
                elif n + sortednum[left] + sortednum[right] > 0:
                    right -= 1
                elif n + sortednum[left] + sortednum[right] == 0:
                    result.append([n, sortednum[left], sortednum[right]])
                    left += 1
                    right -= 1
        for res in result:
            if res not in removed_dup:
                removed_dup.append(res)
        return removed_dup



        
     #   while sortednum[fixed] + sortednum[left] + sortednum[right] != 0:
       #        if sortednum[fixed] + sortednum[left] + sortednum[right] < 0:
       #            fixed += 1
        #           left += 1
       #        elif sortednum[fixed] + sortednum[left] + sortednum[right] > 0:
       #            right -= 1
       #    return [[sortednum[fixed], sortednum[left], sortednum[right]]] 
        
