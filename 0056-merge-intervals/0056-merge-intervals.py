class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort() #This will sort the intervals acc to start time, if the start time is same then the sorting will be done by end time 

        result = [] # here we will add the merged intervals and we will compare the last interval also

        for interval in intervals:
            if not result or result[-1][1] < interval[0]:
                result.append(interval)
            else:
                result[-1][1] = max(result[-1][1],interval[1])
        return result 

        