class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        numSet=set(nums)
        longest=0
        for num in numSet:
            if num-1 not in numSet:
                count=1
                while num+count in numSet:
                    count+=1
                longest=max(longest,count)
        return longest
        