def second_largest(nums):
    first = second = float('-inf')
    for num in nums:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second if second != float('-inf') else None

numbers = [10, 20, 4, 45, 99, 99]
print("Second Largest:", second_largest(numbers))
