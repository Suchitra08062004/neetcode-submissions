class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_map = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in freq_map:
                freq_map[key] = []
            freq_map[key].append(word)

        return list(freq_map.values())
         
        