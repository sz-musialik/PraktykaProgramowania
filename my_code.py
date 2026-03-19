def Add(numbers):
    if not numbers:
        return 0

    numbers = numbers.replace("\n", ",")
    elements = numbers.split(",")
    total = 0

    for element in elements:
        value = int(element)

        if value < 0:
            raise ValueError(f"Negative numbers are not allowed {elements}")

        total += value

    return total

# Add("-5")