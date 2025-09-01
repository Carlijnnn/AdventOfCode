with open('input2.txt', 'r') as file:
     reports = [line.strip() for line in file]

safe = 0

def is_safe(nums):
    unsafe = False
    inc = False
    dec = False
    for j in range(len(nums) - 1):
        diff = abs(int(nums[j]) - int(nums[j + 1]))
        if diff > 3 or diff == 0:
            unsafe = True
            break
        if int(nums[j]) > int(nums[j + 1]):
            inc = True
        if int(nums[j]) < int(nums[j + 1]):
            dec = True
    return not unsafe and inc != dec
    
for i in reports:
    nums = i.split()
    if is_safe(nums):
        safe += 1
    else:
        for j in range(len(nums)):
            nums_copy = nums[:]
            nums.remove(nums[j])
            if is_safe(nums):
                safe += 1
                nums = nums_copy
                break
            else:
                nums = nums_copy

print(safe)