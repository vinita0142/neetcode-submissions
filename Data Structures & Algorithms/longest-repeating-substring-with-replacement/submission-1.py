class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq=defaultdict(int)
        left=0
        maxlen=0
        maxfreq=0
        for right in range(len(s)):
            freq[s[right]]+=1
            maxfreq=max(maxfreq,freq[s[right]])
            while((right-left+1) - maxfreq) > k:
                freq[s[left]]-=1
                left+=1
            maxlen=max(maxlen,right-left+1)
        return maxlen