import heapq
class Solution(object):
    def leastInterval(self, tasks, n):
        """
        :type tasks: List[str]
        :type n: int
        :rtype: int
        """

        time = 0
        heap = []
        dic = {}

        for i in tasks:
            dic[i] = 1 + dic.get(i, 0)

        heap = [-freq for freq in dic.values()]

        while heap:

            temp = []

            for _ in range(n + 1):

                if heap:
                    freq = heapq.heappop(heap)
                    freq += 1

                    if freq < 0:
                        temp.append(freq)

                time += 1

                if not heap and not temp:
                    break

            for freq in temp:
                heapq.heappush(heap, freq)

        return time





        
        