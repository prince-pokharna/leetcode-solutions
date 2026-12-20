class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map1 = {}
        map2 = {}

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            ch1 = s[i]
            ch2 = t[i]

            if ch1 in map1 :
                if map1[ch1] != ch2:
                    return False

            else :
                map1[ch1] = ch2

            if ch2 in map2 :
                if map2[ch2] != ch1:
                    return False
            else :
                map2[ch2] = ch1

        return True