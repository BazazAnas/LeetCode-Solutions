class Solution(object):
    def repeatedSubstringPattern(self, s):
        """
        :type s: str
        :rtype: bool
        """
        n = len(s)

        for size in range(1, n // 2 + 1):
            if n % size == 0:
                if s[:size] * (n // size) == s:
                    return True

        return False
         