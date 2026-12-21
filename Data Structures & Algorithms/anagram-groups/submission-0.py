class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strdict = {}
        for string in strs:
            key = "".join(sorted(string))
            if key in strdict:
                strdict[key].append(string)
            else:
                strdict[key] = [string]
        
        return list(strdict.values())