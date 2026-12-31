class Solution:
    def isPalindrome(self, s: str) -> bool:
        #string same back and forth
        #make it lowercase

        string_joined =  "".join(c for c in s if c.isalnum()).lower()

        left = 0
        right = len(string_joined) - 1

        while left < right:
            for s in string_joined:
                if string_joined[left] != string_joined[right]:
                    return False
                left += 1
                right -= 1
        return True