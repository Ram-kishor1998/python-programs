def rotate_list(number,k):
    if len(number) == 0:
        return None

    for num in range(k):
        last = number.pop()
        number.insert(0,last)

    return number

number = [1,2,3,4,56]
result = rotate_list(number, 2)
print(result)    