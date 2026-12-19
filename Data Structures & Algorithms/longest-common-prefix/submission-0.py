class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        output = ""
        for i in range(len(strs[0])):
            letter = strs[0][i]
            for j in range(len(strs)):
                if(i==len(strs[j]))or(strs[j][i]!=letter):
                    return output
            output+=letter 
            
        return output       
            
                
        