def count_frequency(text):
    frequency = {}
    words = text.lower().split()

    for word in words:
        if word in frequency:
            frequency[word]+= 1
        else:
            frequency[word] = 1

    return frequency

text = "python is developement language, python is useful for dsa"
result = count_frequency(text)
print(result) 


def count_frequency(text):
    frequency = {}

    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    return frequency

text = "aassddffggghhjjkk"
result = count_frequency(text)
print(result)            