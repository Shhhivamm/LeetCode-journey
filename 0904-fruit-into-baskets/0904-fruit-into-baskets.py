class Solution:
    def totalFruit(self, fruits: List[int]) -> int:

        # Brute force: O(n^2)
        # max_len = 0
        # for i in range(len(fruits)):
        #     my_set = set()
        #     for j in range(i, len(fruits)):
        #         my_set.add(fruits[j])
        #         if len(my_set) > 2:
        #             break
        #         max_len = max(max_len, j - i + 1)
        # return max_len


        # Sliding Window + Dictionary: O(n)
        n = len(fruits)
        l = 0
        my_dict = {}
        max_len = 0

        for r in range(n):

            # Add current fruit to the window
            my_dict[fruits[r]] = my_dict.get(fruits[r], 0) + 1

            # If more than 2 fruit types, shrink the window
            while len(my_dict) > 2:

                # Remove the leftmost fruit
                my_dict[fruits[l]] -= 1

                # Remove fruit type if its count becomes 0
                if my_dict[fruits[l]] == 0:
                    del my_dict[fruits[l]]

                l += 1

            # Window now contains at most 2 fruit types
            max_len = max(max_len, r - l + 1)

        return max_len