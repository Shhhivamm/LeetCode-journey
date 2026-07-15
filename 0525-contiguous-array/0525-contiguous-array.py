class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        n = len(nums)
        mp = {}
        curr_sum = 0
        mp[0] = -1 # prefix sum of array before iteration
        result = 0

        for i in range(n):
            #here we treat 0 as -1 cause for a equal 1 and 0 total sum will be 0.
            curr_sum += 1 if nums[i] == 1 else -1
            #Checks the occurence of curr_sum in the map if available update the result
            if curr_sum in mp:
                result = max(result, i - mp[curr_sum])
            else: # if not make a new entry of curr_sum on the index i in the map
                mp[curr_sum] = i
        return result