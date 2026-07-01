class PlantError(Exception):
    pass


def water_plant(plant_name: str) -> None:
    if plant_name == str.capitalize(plant_name):
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: {plant_name}\n"
                         ".. ending tests and returning to main")


def test_watering_system() -> None:
    print("Opening watering system")
    try:
        water_plant("Banana")
        water_plant("Coconut")
    except PlantError as e:
        print(e)
    finally:
        print("Closing watering system")
    print()
    print("Opening watering system")
    try:
        water_plant("Banana")
        water_plant("Coconut")
        water_plant("BROcoLi")
    except PlantError as e:
        print(e)
    finally:
        print("Closing watering system")
    print()
    print("Cleanup always happens, even with errors! I guess")


if __name__ == "__main__":
    test_watering_system()
