class Solution:

    def encode(self, strs: List[str]) -> str:
        toret = ""
        for s in strs:
            toret+= str(len(s)) + "#" + s
        return toret

    def decode(self, s: str) -> List[str]:
        
        toret = []

        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            toret.append(s[j+1:j+length + 1])
            i = j + length + 1

        return toret
