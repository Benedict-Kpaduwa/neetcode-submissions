class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = defaultdict(list)

        for x in strs:
            sortedS = "".join(sorted(x))
            store[sortedS].append(x)
        return list(store.values())
            
            
        
