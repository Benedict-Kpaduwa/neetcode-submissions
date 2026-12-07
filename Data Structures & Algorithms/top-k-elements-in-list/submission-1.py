class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        store = {}
        array_store = []
        result = []


        for num in nums:
            if num in store:
                store[num] += 1
            else:
                store[num] = 1

        for number, frequency in store.items():
            array_store.append([frequency, number])
        array_store.sort()

        while len(result) < k:
            result.append(array_store.pop()[1])
        return result


            
        