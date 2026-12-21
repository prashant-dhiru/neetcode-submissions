class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums) - 1
        result = []

        nums.sort()
        if n < 2:
            return result

        for i in range(n):
            if i > n-2 or nums[i] > 0 :
                # print(f"i={i},n={n},nums[i]={nums[i]}")
                break
            if i > 0 and nums[i]==nums[i-1]:
                continue

            j, k = i+1, n
            while j < k:
                thresome = nums[i] + nums[j] + nums[k]
                if thresome < 0: j += 1
                elif thresome > 0: k -= 1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
                    while nums[k] == nums[k + 1] and j < k:
                        k -= 1
                    
        return result