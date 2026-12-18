class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        m = {}
        if len(s) != len(t):
            return False

        for x in s:
            m[x] = m.get(x, 0) + 1
        
        for y in t:
            if y not in m:
                return False
            m[y] = m[y] - 1
            if m[y] == 0:
                del m[y]
        
        return True
        