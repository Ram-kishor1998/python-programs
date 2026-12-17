def copy_dict(data):
    copied = data.copy()
    return copied

data = {
    "name":"ram",
    "age":26,
    "city":"delhi"
}

new_dict = copy_dict(data)
print("original_list:", data)
print("copy_dict:", new_dict)