class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""

        for ch in s.lower() :
            if "a" <= ch <= "z" or "A" <= ch <= "Z" or "0" <= ch <= "9":
                new_s += ch

        if new_s[::] == new_s[::-1]:
            return True

        return False