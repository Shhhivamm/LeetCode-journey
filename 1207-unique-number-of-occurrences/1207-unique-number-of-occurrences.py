class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:

        #Brute Force 
        # TC - o(n^2)
        # SC - o(n)
        mapp = {}
        for num in arr:
            if num in mapp:
                mapp[num] += 1
            else:
                mapp[num] = 1
        check = []
        for i in mapp.values():
            check.append(i)
        for i in range(len(check)):
            for j in range(i+1,len(check)):
                if check[i] == check[j]:
                    return False
        return True