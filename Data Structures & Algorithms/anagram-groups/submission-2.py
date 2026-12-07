class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = {}

        for x in strs:
            sortedS = "".join(sorted(x))
            if sortedS not in store:
                store[sortedS] = []
            store[sortedS].append(x)
        return list(store.values())
            
            
        
