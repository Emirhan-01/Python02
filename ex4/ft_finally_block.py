#!/usr/bin/env python3


class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error"):
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water '{plant_name}'")


def test_watering_system(p_type: str) -> None:
    print("Testing valid plants...")
    try:
        if p_type == "valid":
            water_plant("Tomato")
            water_plant("Lettuce")
            water_plant("Carrots")
        elif p_type == "invalid":
            water_plant("Tomato")
            water_plant("lettuce")
            water_plant("Carrots")

    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending test and returning to main")

    finally:
        print("Closing watering system\n")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")
    
    try:
        test_watering_system("valid")
        test_watering_system("invalid")
        
    finally:
            print("Cleanup always happens, even with errors!")
