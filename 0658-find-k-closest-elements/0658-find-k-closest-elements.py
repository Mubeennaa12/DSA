class Solution:
    def findClosestElements(self, arr, k, x):
        result=[]
        for num in arr:
            result.append((abs(num-x),num))
        result.sort()
        ans=[]
        for i in range(k):
            ans.append(result[i][1])
        ans.sort()
        return ans