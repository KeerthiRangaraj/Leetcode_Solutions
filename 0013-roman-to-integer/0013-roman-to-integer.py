class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        prev=0
        ans=0

        for ch in s[::-1]:
            n=0
            if ch=='I':
                n=1
            elif ch=='V':
                n=5
            elif ch=='X':
                n=10
            elif ch=='L':
                n=50
            elif ch=='C':
                n=100
            elif ch=='D':
                n=500
            elif ch=='M':
                n=1000
        
            if n<prev:
                ans-=n
            else:
                ans+=n
            prev=n
        return ans