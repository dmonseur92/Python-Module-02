def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    return temp


def test_temperature() -> None:
    valid_input = "25"
    unvalid_input = "abc"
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
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
