class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #return[idx1,idx2] of two numbers
        #numbers have to add up to target
        #idx 1 cannot equal to idx2
        # index1 < index2

        left = 0
        right = len(numbers) - 1

        while numbers[left] + numbers[right] != target:
            if numbers[left] + numbers[right] > target:
                right -= 1
            elif numbers[left] + numbers[right] < target:
                left += 1
        return [left + 1, right+ 1]

