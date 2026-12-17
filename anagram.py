def check_anagram(str1,str2):
    str1 = str1.lower()
    str2 = str2.lower()

    if sorted(str1) == sorted(str2):
        return True
    else:
        return False

result = check_anagram("listen","silent")
print(result)    



def check_anagram(str1,str2):
    if len(str1) != len(str2):
        return False

    for char in str1:
        count1 = 0
        count2 = 0

        for ch in str1:
            if ch == char:
                count1 += 1

        for ch in str2:
            if ch == char:
                count2 += 1

        if count1 != count2:
            return False
    return True

str1 = "silent"
str2 = "listen"
if check_anagram(str1,str2):
    print("yes")
else:
    print("no")        
