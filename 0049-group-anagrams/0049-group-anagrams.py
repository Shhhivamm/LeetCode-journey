class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} # AN empty dictionary to append the lists of anagrams and we will print only values

        for s in strs:
            key = "".join(sorted(s)) # This creates a sorted alphabatic key for each string

            if key not in groups:
                groups[key] = [] # if there's a new key which is not available in the dictionary then create a new key with empty list so that we can append in that list 
            groups[key].append(s) # Add the string to its related sorted key 
        return list(groups.values()) # return only the values of the dictionary in the form of list