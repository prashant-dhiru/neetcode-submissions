class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for s in strs:
            anaDS = [0] * 26
            for char in s:
                anaDS[ord(char) - ord('a')] += 1
            
            result[tuple(anaDS)].append(s)

        return list(result.values())