def mergesort(nums,l,r):
    if l>=r:
        return
    mid = (l+r)//2
    print("before mergesort: ",nums)
    mergesort(nums,l,mid)
    print("after mergesort",nums)
    mergesort(nums,mid+1,r)

nums = [5,4,3,1,2,7]
mergesort(nums,0,len(nums)-1)