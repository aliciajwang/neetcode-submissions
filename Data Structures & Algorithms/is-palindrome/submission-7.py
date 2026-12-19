class Solution:
    def isPalindrome(self, s: str) -> bool:

        pointer1 = 0
        pointer2 = len(s) - 1

        while pointer1 < pointer2:

            while pointer1 < pointer2 and not s[pointer1].isalnum():
                pointer1+=1
            while pointer1 < pointer2 and not s[pointer2].isalnum():
                pointer2-=1

            char1= s[pointer1].upper()
            char2 = s[pointer2].upper()

            if char1 != char2:
                return False
            pointer1+=1
            pointer2-=1

        return True


        