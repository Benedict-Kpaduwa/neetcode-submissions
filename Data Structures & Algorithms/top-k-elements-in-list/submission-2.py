class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        store = {}
        arr_store = []
        result = []

        for num in nums:
            if num in store:
                store[num] += 1
            else:
                store[num] = 1
        
        #convert the dictionary to an array

        for number, frequency in store.items():
            arr_store.append([frequency, number])
        arr_store.sort()

        while len(result) < k:
            result.append(arr_store.pop()[1])
        return result



            
        