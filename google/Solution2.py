
global idx
idx = 1

def filltree(n,arr):
  global idx
  if(2*n<len(arr)):
    filltree(2*n,arr)
    filltree(2*n+1,arr)
  arr[n]=idx
  idx=idx+1

def solution(h,q):
  arr=[0 for _ in range(2**h)]
  filltree(1,arr)
  print(arr)
  


#solution(5, [1,4,6])
#solution(3, [1, 4, 7]); #3, 6, -1
#solution(4, [1, 2, 3]); #3, 3, 7
#solution(3, [7, 3, 5, 1]); #-1,7,6,3
#solution(5, [19, 14, 28]); #21,15,29