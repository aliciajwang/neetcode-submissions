class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False
        brackets = []
        for x in s:
            
            if x == '(' or x =='{' or x=="[":
                brackets.append(x)
            else:
                if not brackets:
                    return False
                top = brackets.pop()
                if (x == ')' and top != '(') or (x == '}' and top != '{') or (x == ']' and top != '['):
                    return False

        return not brackets
        