def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
        case 1:
            42/0
        case 2:
            open("/non/existent/file")
        case 3:
            "yolo" + 42
        case _:
            return


def test_error_types() -> None:
    op1 = 0
    op2 = 1
    op3 = 2
    op4 = 3
    op5 = 4

    try:
        print(f"Testing operation {op1}...")
        garden_operations(op1)
    except (ValueError, TypeError) as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        print(f"Testing operation {op2}...")
        garden_operations(op2)
    except ZeroDivisionError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        print(f"Testing operation {op3}...")
        garden_operations(op3)
    except FileNotFoundError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        print(f"Testing operation {op4}...")
        garden_operations(op4)
    except TypeError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        print(f"Testing operation {op5}...")
        garden_operations(op5)
        print("Operation completed successfully")
    except (ValueError, TypeError) as e:
        print(f"Caught {type(e).__name__}: {e}")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print()
    print("All error types tested successfully!")
