#finding second largest element

nums = list(map(int, input("Enter a number:").split()))
unique_nums = list(set(nums))
nums_sorted = sorted(unique_nums)
print("The second largest element in a set is:", nums_sorted[-2])