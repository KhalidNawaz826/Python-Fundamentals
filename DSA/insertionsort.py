nums = [5,4,2,1,3]

n = len(nums)
for i in range(1,n):
    curr = nums[i]
    j = i -1
    while j>=0 and nums[j] > curr:
        nums[j+1] = nums[j]
        j-=1
    nums[j+1] = curr
print(nums)
