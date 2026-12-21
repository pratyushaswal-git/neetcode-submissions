class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sets = sorted(set(s))
        sett = sorted(set(t))

        if sets != sett:
            return False

        dicts = {}
        dictt = {}
        for ch in sets:
            dicts[ch] = s.count(ch)

        for ch in sett:
            dictt[ch] = t.count(ch)

        if dicts != dictt:
            return False
        return True