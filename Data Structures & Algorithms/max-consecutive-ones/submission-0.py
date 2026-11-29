class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        output = 0
        max_output = []

        for i in nums:
            if i == 1:
                output += 1
            else:
                max_output.append(output)
                output = 0
        max_output.append(output)
        
        return max(max_output)

    
    
        