#!/usr/bin/env python3


def garden_operations(errno: int) -> None:
    if errno == 0:
        int("abc")
    elif errno == 1:
        5 / 0
    elif errno == 2:
        open("nonefile.txt")
    elif errno == 3:
        "text" + 5
    else:
        return


def test_errors() -> None:
    print("=== Garden Error Types Demo ===")

    for i in range(4):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)

        except Exception as e:
            print(f"Caugth {type(e).__name__}: {e}")

    print("\nAll error types tested succesfully!")


if __name__ == "__main__":
    test_errors()
