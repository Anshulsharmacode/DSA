# Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1.

# You must write an algorithm with O(log n) runtime complexity.
 
nums = [-1,0,3,5,9,12]
target = 9

left= 0
right = len(nums)-1

while left <=right :
    mid = (left +right) //2
    
    if nums[mid] == target:
        print(True)
        
    if nums[mid]< target:
        right = mid-1
    
    
    else:
        left=mid+1
        
print("-1") 