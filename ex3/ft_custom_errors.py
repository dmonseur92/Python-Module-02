class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden error"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown Plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown Water error"):
        super().__init__(message)


def no_plant_error(plants: int) -> None:
    if plants == 0:
        raise GardenError("No plants in Garden")


def negative_plant_error(plants: int) -> None:
    if plants < 0:
        raise GardenError()


def plant_is_alive(live: bool) -> None:
    if not live:
        raise PlantError("Plant is dead :(")


def no_water_error(liter: int) -> None:
    if liter <= 0:
        raise WaterError("No Water available")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    try:
        no_plant_error(0)
    except GardenError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        negative_plant_error(-10)
    except GardenError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        plant_is_alive(False)
    except PlantError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        no_water_error(0)
    except WaterError as e:
        print(f"Caught {type(e).__name__}: {e}")
    try:
        no_water_error(0)
    except GardenError as e:
        print(f"Caught {type(e).__name__}: {e}")
    print("\nAll custom error types work correctly!")
