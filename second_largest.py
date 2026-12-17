def second_largest(number):
    largest = max(number)
    number.remove(largest)
    second = max(number)
    return second

number = [1,2,3,5,6,7]
result = second_largest(number)
print(result)


def second_largest(number):
    number.sort()
    if len(number) < 2:
        return None

    return number[-2]

number = [5,7,8,9,0]
result = second_largest(number)
print(result)