

 
  
        
def linear_search (arr,target):
    for i in range(len(arr)):
        if(arr[i]==target):
            return i
        return -1
arr=[10,20,30,40,50]    
target=float(input("enter the target:"))
result=linear_search(arr,target)
if(result!=-1):
    print("element found at index:",result)
else:
    print("element not found")

    
def binary_search(arr,target):
    lb=0
    ub=len(arr)-1
    while lb<=ub:
        mid=(lb+ub)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            lb=mid+1
        else:
            lb=mid-1
    return-1
arr=[1,2,3,4,5]
target=int(input("enter the target value:"))
result=binary_search(arr,target)
if result != -1:
    print("element is  found at index:",result)
else:
    print("elemeni is not found")  