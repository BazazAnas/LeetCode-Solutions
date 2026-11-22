class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = 0 
        Sum = 0
        window = float('inf')

        for right in range(len(nums)):
            Sum += nums[right]

            while Sum >= target:
                window = min(window , right - left + 1)
                Sum -= nums[left]
                left +=1
            
        return 0 if window == float('inf') else window
                