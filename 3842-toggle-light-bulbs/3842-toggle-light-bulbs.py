class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={} 
        result=[]
        for i,bulb in enumerate(bulbs):
            if bulb not in freq:
                freq[bulb]=1
            else:
                freq[bulb]+=1
        for bulb,frq in freq.items():
            if frq%2!=0:
                result.append(bulb)
        result.sort()
        return result