nums = [7,3,5,1,4,2]
n = len(nums)
for i in range(n):
    for j in range(n-i-1):
        if nums[j]>nums[j+1]:
            temp = nums[j]
            nums[j]=nums[j+1]
            nums[j+1]=temp
            print(i,j,nums)

print("finally",nums)