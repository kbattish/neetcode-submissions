class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        seen = set()
        for i in range(len(strs)):
            if strs[i] in seen:
                continue
            subans = [strs[i]]
            seen.add(strs[i])
            for j in range(i+1, len(strs)):
                if sorted(strs[i]) == sorted(strs[j]):
                    subans.append(strs[j])
                    seen.add(strs[j])
                else:
                    continue
            
            ans.append(subans)
        return ans
