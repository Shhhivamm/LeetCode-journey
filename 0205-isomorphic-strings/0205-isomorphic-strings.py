class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        
        if s == t:
            return True
        
        map_st= {}
        map_ts= {}

        for c1,c2 in zip(s,t):
            #check if a character is present in map but mapped to different character --> CONFLICT
            if c1 in map_st and map_st[c1] != c2:
                return False
            if c2 in map_ts and map_ts[c2] != c1:
                return False
            #Mapping and reverse Mapping
            map_st[c1] = c2
            map_ts[c2] = c1
        return True