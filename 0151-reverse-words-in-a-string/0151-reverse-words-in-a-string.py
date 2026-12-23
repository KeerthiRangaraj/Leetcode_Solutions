class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        
       
        l = []
        word = ""

        for ch in s:
            if ch != " ":
                word += ch
            else:
                if word:
                    l.append(word)
                    word = ""

        if word:
            l.append(word)

        ans = ""
        for i in range(len(l)-1, -1, -1):
            ans += l[i]
            if i != 0:
                ans += " "
        return ans  