class Solution:
    def findLucky(self, arr: List[int]) -> int:
        mapp = {}

        # Frequency mapping of each values of the array
        for num in arr:
            if num in mapp:
                mapp[num] += 1
            else:
                mapp[num] = 1
        ans = -1

        # mapp.items() stores the values in the form of tuples 
        #dict_items([(2, 2), (3, 1), (4, 5)])
        # so num and freq iterate both the key and value in the dictionary
        # When it is encounters a situation num == freq or (key == value) it updates the ans
        for num, freq in mapp.items():  
            if num == freq:
                ans = max(ans,num)
        return ans