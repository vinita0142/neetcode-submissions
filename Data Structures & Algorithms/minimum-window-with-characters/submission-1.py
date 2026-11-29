class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t)> len(s):
            return ""

        count={}

        for ch in t:
            count[ch]=count.get(ch,0)+1
        
        remaining=len(t)
        left=0
        minlen=float("inf")
        start=0


        for right in range(len(s)):
            ch=s[right]
            if(count.get(ch,0)>0):
                remaining-=1
            count[ch]=count.get(ch,0)-1

            while remaining==0:
                if right-left+1<minlen:
                    minlen=right-left+1
                    start=left
                count[s[left]]+=1
                if count[s[left]]>0:
                    remaining+=1
                left+=1
        if minlen==float("inf"):
            return ""
        return s[start:start+minlen]
        