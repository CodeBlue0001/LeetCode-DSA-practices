class Solution:
    def closestTarget(self, words: list[str], target: str, startIndex: int) -> int:
        hash_map = {} # string:[pos,pos]
        n=len(words)
        for pos,word in enumerate(words):
            if word not in hash_map:
                hash_map[word] = [pos]
            else:
                hash_map[word] += [pos]
        # print(hash_map)
        if target not in hash_map:
            return -1
        positions = hash_map[target]
        distance = float(inf)
        for pos in positions:
            distance=min(distance,abs((pos-startIndex+n)%n),abs((startIndex-pos+n)%n))
        return distance
