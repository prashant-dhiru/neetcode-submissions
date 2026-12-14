class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums) #{num1: count}
        buck = defaultdict(list) #{count: [num1,num2]}
        for num, count in count.items():
            buck[count].append(num)
        

        res = []
        sorted_freq = list(buck.keys())
        sorted_freq.sort()
        while k:
            items = buck.get(sorted_freq.pop())
            res.extend(items)   
            k -= len(items)

        # print(res) 
        return res