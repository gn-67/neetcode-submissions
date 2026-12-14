class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numCount = collections.Counter(nums)

        result = sorted(list(numCount.items()), key = lambda x : x[1], reverse = True)
   
        return [x[0] for x in result[0:k]]



        