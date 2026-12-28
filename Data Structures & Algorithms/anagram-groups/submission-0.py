class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        anagram_map = defaultdict(list)
        for i in strs:
            sorted_keys = "".join(sorted(i))
            anagram_map[sorted_keys].append(i)
        return list(anagram_map.values())