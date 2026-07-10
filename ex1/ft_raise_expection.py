#!/usr/bin/env python3


def input_temperature(value: str) -> int:
    value = int(value)
    if value < 0:
        raise ValueError(f"{value}°C is too cold for plants (min 0°C)")
    if value > 40:
        raise ValueError(f"{value}°C is too hot for plants (max 40°C)")
    return value


def test_temperature(value2) -> None:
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
    test_temperature("-50")
    test_temperature("100")
    print("\nAll tests completed - program didn't crash!")
