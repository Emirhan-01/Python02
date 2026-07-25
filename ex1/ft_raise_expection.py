#!/usr/bin/env python3


def input_temperature(value: str) -> int:
    temp_value = int(value)
    if temp_value < 0:
        raise ValueError(f"{temp_value}°C is too cold for plants (min 0°C)")
    if temp_value > 40:
        raise ValueError(f"{temp_value}°C is too hot for plants (max 40°C)")
    return temp_value


def test_temperature(value2: str) -> None:
    print(f"Input data is '{value2}'")

    try:
        value = input_temperature(value2)
        print(f"Temperature is now {value}°C\n")

    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":
    print("=== Garden Temperature Cehcker ===\n")
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("\nAll tests completed - program didn't crash!")
