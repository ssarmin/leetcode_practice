class Solution:
    def reverseWords(self, s: str) -> str:
        l = s.split()
        l.reverse()
        r_s = " ".join(l)
        return r_s

# " null "
# "         blue       42         "
