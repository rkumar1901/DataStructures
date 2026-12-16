import random
class RandomizedSet:

    def __init__(self):
        self.nums = []
        self.dic = {}

    def insert(self, val: int) -> bool:
        if val in self.dic:
            return False

        self.nums.append(val)
        self.dic[val] = len(self.nums) - 1

        return True

    def remove(self, val: int) -> bool:
        if val not in self.dic:
            return False

        idx = self.dic[val]
        self.nums[idx] = self.nums[-1]
        self.dic[self.nums[-1]] = idx

        self.nums.pop()
        del self.dic[val]

        return True
        
    def getRandom(self) -> int:
        return random.choice(self.nums)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()