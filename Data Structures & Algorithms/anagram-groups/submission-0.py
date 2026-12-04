from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = defaultdict(list)

        for word in strs:
            sort = "".join(sorted(word))
            output[sort].append(word)
        
        return list(output.values())