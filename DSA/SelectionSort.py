nums =[7,3,5,1,4,2]
n = len(nums)
for i in range(n-1):
    for j in range(i+1,n):
        if nums[i]>nums[j]:
            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp
            print(i,j,nums)

print("Final List: ",nums)