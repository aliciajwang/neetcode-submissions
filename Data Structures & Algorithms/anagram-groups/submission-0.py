class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        if not strs:
            return [[]]
        the_map = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in the_map:
                the_map[key] = []
            the_map[key].append(word)

        return list(the_map.values())


