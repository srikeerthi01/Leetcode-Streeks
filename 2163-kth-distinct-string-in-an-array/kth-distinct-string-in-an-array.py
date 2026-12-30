class Solution(object):
    def kthDistinct(self, arr, k):
        d = {}
        for i in  range(0,len(arr)):
            d[arr[i]] = d.get(arr[i],0) + 1
        a = []
        for i in arr:
            if d[i] == 1:
                a.append(i)
        if len(a) < k:
            return ""
        return a[k-1]
        
        
        
        