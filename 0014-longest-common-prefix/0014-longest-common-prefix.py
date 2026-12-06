class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix=""
        for i in range(len(strs[0])):
            c=strs[0][i]
            for w in strs:
                if  i>=len(w) or w[i]!=c :
                    return prefix
            prefix+=c
        return prefix

        