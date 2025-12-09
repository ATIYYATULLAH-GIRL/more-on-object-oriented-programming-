class pairfinder:
    def __init__(self, numbers):
        self.numbers=numbers
    def find_pairs(self, target):
        pairs=[]
        for i in range(len(self.numbers)):
            for j in range(i+1,len(self.numbers)):
                if self.numbers[i]+self.numbers[j]==target:
                    pairs.append((self.numbers[i],self.numbers[j]))
        return pairs
numbers=[1,2,3,4,5]
target=6
pf=pairfinder(numbers)
pairs=pf.find_pairs(target)
print(pairs)