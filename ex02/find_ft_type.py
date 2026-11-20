from typing import Any

def all_thing_is_obj(object: Any) -> int:
    obj_type = type(object).__name__

    if obj_type not in {"str", "list", "set", "tuple", "dict"}:
        print("Type not found")
        return 42
    if obj_type == "str":
        obj_type = object + " is in the kitchen"
    print(f"{obj_type.capitalize()} : {type(object)}")
    return 42


