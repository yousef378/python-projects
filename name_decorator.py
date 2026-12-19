user_name = input("please enter your name:")

def name_decoractor(name="unknown"):
    return f"★彡{name}彡★"

if user_name:
    print(name_decoractor(user_name))
else:
    print(name_decoractor())