def first_non_repeating_char(s):
    for char in s:
        if s.count(char) == 1:
            return char

s = "swiss"
result  = first_non_repeating_char(s)
print(result)        


def non_repeating_char(s):
    new_list = []

    for char in s:
        if s.count(char) == 1:
            new_list.append(char)

    return new_list

s = "swiss"
result = non_repeating_char(s)
print(result)        