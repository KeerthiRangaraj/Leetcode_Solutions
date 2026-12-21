class Solution(object):
    def repeatedStringMatch(self, a, b):
        """
        :type a: str
        :type b: str
        :rtype: int
        """
        n= (len(b)+len(a)-1) // len(a)
        if b in a*n:
            return n
        if b in a*(n+1):
            return n+1
        else:
            return -1
       