def reverse_lists(number):
    reversed_list = []

    for num in number:
        reversed_list.insert(0,num)

    return reversed_list

number = [1,2,3,4,5,6]
result = reverse_lists(number)
print(result)  


def reverse_lists(number):

    reversed_list = int(str(number)[::-1])

    return reversed_list

result = reverse_lists(6789)

print(result)