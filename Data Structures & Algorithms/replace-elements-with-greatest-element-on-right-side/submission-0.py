class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        firs=0
        for i in range(1, len(arr)):
            arr[firs] = max(arr[i:len(arr)])
            firs+=1
        arr[-1]=-1
        return arr

