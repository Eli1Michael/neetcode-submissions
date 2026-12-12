class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
           return False
        
        SSorted={}
        TSorted={}

        for i in range(len(s)):
               SSorted[s[i]]=1+ SSorted.get(s[i],0)
               TSorted[t[i]]= 1+ TSorted.get(t[i],0) 
        return TSorted==SSorted



    
        


            

        