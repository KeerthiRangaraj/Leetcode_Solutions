class Solution(object):
    def applyOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        for i in range(n-1):
            if nums[i] == nums[i+1]:
                nums[i]*=2
                nums[i+1]=0
        zeros=nums.count(0)
        result=[x for x in nums if x!=0]+[0]*zeros
        return result