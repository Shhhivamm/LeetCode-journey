class Solution:
    def longestPalindrome(self, s: str) -> int:

        # HASHMAP APPROACH
        mapp = {}
        for ch in s:
            if ch in mapp:
                mapp[ch] += 1
            else:
                mapp[ch] = 1
        length = 0
        odd_val = False

        for count in mapp.values():

            if count % 2 ==0:
                length += count
            else:
                length += count - 1
                odd_val = True
            
        if odd_val:
            length +=  1
        return length