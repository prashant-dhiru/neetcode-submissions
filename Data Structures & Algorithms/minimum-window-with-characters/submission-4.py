class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res, resL = [-1, -1], 100_001

        window, count_t = defaultdict(int), Counter(t)
        have, need = 0, len(count_t)

        l = 0 
        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            if c in count_t and window[c] == count_t[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resL:
                    res = [l, r]
                    resL = r - l + 1
                
                window[s[l]] -= 1

                if s[l] in count_t and window[s[l]] < count_t[s[l]]:
                    have -= 1
                
                l += 1
            
        return s[res[0]:res[1]+1]

