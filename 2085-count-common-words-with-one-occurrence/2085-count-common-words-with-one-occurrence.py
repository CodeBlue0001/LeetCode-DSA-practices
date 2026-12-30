class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        word1_map=Counter(words1)
        word2_map=Counter(words2)
        count=0
        for s in words2:
            if word1_map[s]==word2_map[s] and word2_map[s]==1:
                count+=1
        return count