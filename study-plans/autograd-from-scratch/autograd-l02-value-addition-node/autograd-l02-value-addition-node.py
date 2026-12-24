def value_addition_node(left: dict, right: dict, output_id: str) -> dict:
    """
    Returns an addition node with id, data, grad, op, and the original parents.
    """
    dictionary = dict()
    dictionary["id"] = output_id
    dictionary["data"] = left["data"] + right["data"]
    dictionary["grad"] = 0.0
    dictionary["op"] = "+"
    dictionary["parents"] = [left, right]

    return dictionary