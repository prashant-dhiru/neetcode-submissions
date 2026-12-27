class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="" : return ""
        res, resL = [-1,-1], float("infinity")
        countT, window = {}, {} 

        # for c in t:
        #     countT[c] = 1 + countT.get(c, 0)
        
        countT = dict(Counter(t))
        
        have, need = 0, len(countT)
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in countT and window[c] == countT[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resL :
                    res = [l, r]
                    resL = r - l + 1
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1


        return s[res[0]:res[1]+1]