class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
          Largest=0
          LastLarge=0
          if i==(len(arr)-1):
              arr[i]=-1
              break
          for k in range(i+1,len(arr)):
            if arr[k]>=Largest:
                LastLarge= arr[k]
                Largest=max(Largest,LastLarge)
                arr[i]=Largest              
        return arr

        