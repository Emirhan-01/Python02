#!/usr/bin/env python3


def input_temperature(value: str) -> int:
    return int(value)


def test_temperature(value2: str) -> None:
    print(f"Input data is '{value2}'")

    try:
        value = input_temperature(value2)
        print(f"Temperature is now {value}°C\n")

    except ValueError as e:
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature("25")
    test_temperature("abc")
    print("\nAll tests completed - program didn't crash!")
