class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        freq = [0,0,0] # frequency array to keep count of a,b,c
        l , result = 0,0

        for r in range(len(s)):
            freq[ord(s[r]) - 97] += 1 # increment the value of frequency with respective index

            while freq[0] > 0 and freq[1] > 0 and freq[2] > 0: #window containing all the characters
                freq[ord(s[l]) - 97] -= 1 #Shrinking the window from the left
                l += 1
            result += l
        return result