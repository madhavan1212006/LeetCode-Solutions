class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        f={}
        for i in nums:
            if i not in f:
                f[i]=1
            else:
                f[i]+=1
        m_k=None
        m_v=float('-inf')
        for k,v in f.items():
            if v>m_v:
                m_v=v
                m_k=k
        return m_k
        
            
        