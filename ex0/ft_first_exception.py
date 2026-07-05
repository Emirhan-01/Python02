def input_temperature(value: str) -> int:
	return int(value)



def test_temperature() -> None:
	print("=== Garden Temperature ===", end= "\n\n")

	valid = "25"
	print(f"Input data is '{valid}'")
	value1 = input_temperature(valid)
	print(f"Temperature is now {value1}°C\n")

	invalid = "abc"
	print(f"Input data is '{invalid}'")

	try:
		invalid = input_temperature(invalid)
		print(f"Temperature is now {invalid}°C")

	except ValueError as e:
		print(f"Caught input_temperature error: {e}")

	print("\nAll tests completed - program didn't crash!")

test_temperature()
