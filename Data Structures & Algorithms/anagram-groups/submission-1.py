class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        unique = defaultdict(list)
        for s in strs:
            unique[tuple(sorted(s))].append(s)
        return [sub for sub in unique.values()]