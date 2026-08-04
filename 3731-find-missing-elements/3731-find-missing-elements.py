class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        mini = min(nums)
        maxi = max(nums)
        present = set(nums)

        missing = []
        for i in range(mini, maxi + 1):
            if i not in present:
                missing.append(i)
        
        return missing