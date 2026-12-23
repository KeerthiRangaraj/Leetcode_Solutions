class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if s==" ":
            return True
        new_s = re.sub(r"[^a-z0-9]", "", s.lower())
        n=len(new_s)
        left=0
        right=n-1
        while left<right:
            if new_s[left]!=new_s[right]:
                return False
            else:
                left+=1
                right-=1
                
        return True
            
        

        
        