def flatten_list(number):
    new_list = []

    for num in number:
        if isinstance(num,list):
            new_list.extend(flatten_list(num))
        else:
            new_list.append(num)

    return new_list

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_list(number)
print(result) 


def flatten_list(number,depth):
    new_list = []

    for num in number:
        if isinstance(num,list) & depth > 0:
            new_list.extend(flatten_list(num, depth - 1))
        else:
            new_list.append(num)

    return new_list        

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_list(number,3)
print(result)


def flatten_dict(data):
    new_dict = {}

    for key , value in data.items():
        if isinstance(value,dict):
            new_dict.update(flatten_dict(value))
        else:
            new_dict[key] = value

    return new_dict

data = {
    "name":"ram",
    "age":27,
    "data1":{
        "city":"delhi",
        "village":"jatoli",
        "data2":{
            "house no":381
        }
    }
} 
data["data1"]["data2"]["house no"] = 382
result = flatten_dict(data)
print(result)           
