def NULL_not_found(object: any) -> int:
    type_of_obj = type(object)

    type_names = {
        int: "Zero",
        str: "Empty",
        bool: "Fake"
    }

    if object is None:
        print(f"Nothing: {object} {type_of_obj}")
        return 0
        
    elif type_of_obj is float and object != object:
        print(f"Cheese: nan {type_of_obj}")
        return 0
        
    elif type_of_obj in type_names:
        if type_of_obj is int and object == 0:
            print(f"{type_names[type_of_obj]}: {object} {type_of_obj}")
            return 0
        elif type_of_obj is str and object == "":
            print(f"{type_names[type_of_obj]}: {type_of_obj}")  # Matches exact output format for empty string
            return 0
        elif type_of_obj is bool and object is False:
            print(f"{type_names[type_of_obj]}: {object} {type_of_obj}")
            return 0

    print("Type not Found")
    return 1
