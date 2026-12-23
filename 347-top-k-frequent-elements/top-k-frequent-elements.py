class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        buckets = [[] for i in range(len(nums)+1)]
        dic = {}
        res = []

        for i in nums:
            dic[i] = 1 + dic.get(i, 0)

        for key,value in dic.items():
            buckets[value].append(key)

        for bucket_num in range(len(buckets) - 1, 0, -1):

            while buckets[bucket_num] and k > 0:
                    res.append(buckets[bucket_num].pop())
                    k -= 1

            if k == 0:
                return res 



        