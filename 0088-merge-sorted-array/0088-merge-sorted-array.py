class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:

        # Last position where we will place an element
        last = m + n - 1

        # Merge from the back to avoid overwriting
        # the elements already present in nums1
        while m > 0 and n > 0:

            # Compare the largest remaining elements
            if nums1[m - 1] > nums2[n - 1]:

                # Place the larger element at the last position
                nums1[last] = nums1[m - 1]
                m -= 1

            else:
                nums1[last] = nums2[n - 1]
                n -= 1

            # Move to the next position from the right
            last -= 1

        # If nums2 still has elements left,
        # copy them into nums1
        while n > 0:
            nums1[last] = nums2[n - 1]
            n -= 1
            last -= 1


'''
Complexity
Time Complexity: O(m + n)

Each element from both arrays is processed at most once.

Space Complexity: O(1)

No extra array is created; the merge is performed in-place.
'''