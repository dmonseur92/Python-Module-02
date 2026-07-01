def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    t_max = 40
    t_min = 0
    if temp > t_max:
        raise Exception(f"{temp}°C is too hot for plants (max 40°C)")
    elif temp < t_min:
        raise Exception(f"{temp}°C is too cool for plants (min 0°C)")
    else:
        return temp


def test_temperature() -> None:
    valid_input = "25"
    unvalid_input = "abc"
    temp_hot = "100"
    temp_cold = "-50"
    print("=== Garden Temperature ===\n")
    print(f"Input data is '{valid_input}'")
    try:
        print(f"Temperature is now {input_temperature(valid_input)}°C")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    print()
    print(f"Input data is '{unvalid_input}'")
    try:
        print(f"Temperature is now {input_temperature(unvalid_input)}°C")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    print()
    print(f"Input data is '{temp_hot}'")
    try:
        print(f"Temperature is now {input_temperature(temp_hot)}°C")
    except Exception as err:
        print(f"Caught input_temperature error: {err}")
    print()
    print(f"Input data is '{temp_cold}'")
    try:
        print(f"Temperature is now {input_temperature(temp_cold)}°C")
    except Exception as err:
        print(f"Caught input_temperature error: {err}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
