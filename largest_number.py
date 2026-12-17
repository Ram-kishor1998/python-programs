def find_largest(number):
    largest = number[0]

    for num in number:
        if num > largest:
            largest = num

    return largest

number = [12,13,14,15,56,67,89,90]
result = find_largest(number)
print(result)        