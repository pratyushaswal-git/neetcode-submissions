class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""
        codestr = ""
        for each in strs:
            codestr += str(len(each)) + "#" + each
        
        return codestr


    def decode(self, s: str) -> List[str]:
        stringlist = []
        i=0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            stringlist.append(s[j+1: j+1+length])
            i = j+1+length

        return stringlist
