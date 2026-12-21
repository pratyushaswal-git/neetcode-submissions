class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        fdict = {}
        for num in nums:
            if num not in fdict:
                fdict[num] = 1
            else:
                fdict[num] += 1

        keynums = sorted(fdict, key=fdict.get, reverse = True)
        return keynums[:k]