class Solution:
    def closestTarget(self, words: list[str], target: str, startIndex: int) -> int:
        hash_map = {} # string:[pos,pos]
        n=len(words)
        for pos,word in enumerate(words):
            if word ==target:
                if word not in hash_map:
                    hash_map[word] = [pos]
                else:
                    hash_map[word] += [pos]

        if target not in hash_map:
            return -1
        position = hash_map[target]
        distance = float(inf)
        for pos in position:
            direct = abs(pos - startIndex)
            distance = min(distance, direct, n - direct)
        return distance
