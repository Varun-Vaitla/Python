#Convert strings into uppercase
Title_one="this is map funtion"


def upper_case(n):
    return n.upper()

result=map(upper_case,Title_one)
print(list(result))