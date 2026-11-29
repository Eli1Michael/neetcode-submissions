class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        output = 0
        max_output = 0

        for i in nums:
            if i == 1:
                output += 1
            else:
                max_output=max(max_output,output)
                output = 0
        max_output=max(max_output,output)

        return max_output

    
    
        