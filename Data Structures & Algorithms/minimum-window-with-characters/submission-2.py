class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res, resL = [-1,-1], float("infinity")

        have, need = defaultdict(int), dict(Counter(t))
        have_count, need_count = 0, len(need)

        l = 0

        for r in range(len(s)):
            c = s[r]
            have[c] += 1

            if c in need and have[c] == need[c]:
                have_count += 1
            
            while have_count == need_count:
                if (r - l +1) < resL:
                    res = [l, r]
                    resL = r - l + 1
            
                have[s[l]] -= 1
                if s[l] in need and have[s[l]] < need[s[l]]:
                    have_count -= 1
                l += 1

        return s[res[0]: res[1]+1]
