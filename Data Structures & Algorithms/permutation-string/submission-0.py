class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        freq1={}
        freq2={}

        for ch in s1:
            freq1[ch]=freq1.get(ch,0)+1
        left=0

        for right in range(len(s2)):
            ch=s2[right]
            freq2[ch]=freq2.get(ch,0)+1

            while right-left+1 > len(s1):
                freq2[s2[left]]-=1
                if freq2[s2[left]]==0:
                    del freq2[s2[left]]
                left+=1
            if freq1==freq2:
                return True
        return False
