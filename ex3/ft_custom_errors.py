#!/usr/bin/env python3


class GardenError(Exception):
    def __init__(self, message: str = "A general garden error occurred"):
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error"):
        super().__init__(message)


def check_plant(status: str) -> None:
    if status == "wilting":
        raise PlantError("The tomato plant is wilting!")


def check_water(level: int) -> None:
    if level < 15:
        raise WaterError("Not enough water in the tank!")


def test_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")

    print("Testint PlantError...")
    try:
        check_plant("wilting")
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        check_water(14)
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("\nTesting catching all garden errors...")
    try:
        check_plant("wilting")
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    try:
        check_water(14)
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_errors()
