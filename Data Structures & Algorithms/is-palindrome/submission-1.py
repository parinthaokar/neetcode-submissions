class Solution:
    def isPalindrome(self, s: str) -> bool:

        #take the string and make it one whole peice 
        #some how check the string from left and right and see if the letters match

        joined_str = "".join(c for c in s if c.isalnum()).lower()

        leftnum = 0
        rightnum = len(joined_str) - 1


        while leftnum < rightnum:
            if joined_str[leftnum] != joined_str[rightnum]:
                return False
            leftnum += 1
            rightnum -= 1
        return True

        