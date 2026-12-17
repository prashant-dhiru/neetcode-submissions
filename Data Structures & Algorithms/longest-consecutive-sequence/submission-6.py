class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        result = 0 
        for num in nums:
            if (num-1) in seen:
                continue #already part of a sequence
            current_length = 1
            while num+1 in seen:
                current_length += 1
                num += 1
            
            result = max(current_length, result)

        return result  