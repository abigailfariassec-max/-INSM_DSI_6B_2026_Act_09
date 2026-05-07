def is_overheating(temp_c):
    if not isinstance(temp_c, (int, float)):
        raise TypeError("Invalid type")

    if temp_c < 0:
        raise ValueError("Sensor error: negative temperature")

    if temp_c < 0:
        raise ValueError("Reading error")
    return temp_c > 80