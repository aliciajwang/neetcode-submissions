class Solution:
    def isValid(self, s: str) -> bool:

        thestack = []
        if not s:
            return True

        for paren in s:

            if paren == ")":
                if not thestack or thestack.pop() != "(":
                    return False
            
            elif paren == "}":
                if not thestack or thestack.pop() !="{":
                    return False
         
            elif paren == "]":
                if not thestack or thestack.pop()!="[":
                    return False
                
            else:
                thestack.append(paren)


        return True if not thestack else False
    
