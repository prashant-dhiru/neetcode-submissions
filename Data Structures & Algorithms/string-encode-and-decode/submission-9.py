class Solution:

    def encode(self, strs: List[str]) -> str:
        # Hello World 132 #
        # 5#Hello5#World3#1231##
        res = ''
        for string in strs:
            res += str(len(string)) + '#' + string 
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s) :
            j=i
            while j < len(s) and (s[j] != '#'): j += 1
            word_length = int(s[i:j])
            i = j + 1
            j = i + word_length
            res.append(s[i:j])
            i = j
        return res
        