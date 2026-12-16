class Solution(object):
    def mostFrequentEven(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count={}
        for i in nums:
            if i%2==0:
                count[i]=count.get(i,0)+1
        if not count:
            return -1
        max_frequency=max(count.values())
        result=float('inf')
        for key,value in count.items():
            if value == max_frequency:
                result=min(result,key)
        return result