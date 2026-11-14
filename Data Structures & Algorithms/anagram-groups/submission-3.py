from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)

        for word in strs:
            sorted_words = ''.join(sorted(word))
            grouped[sorted_words].append(word)
        return list(grouped.values())