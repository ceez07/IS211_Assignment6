# conversions_refactored.py
# This file contains the custom exception and one general convert() function.


class ConversionNotPossible(Exception):
    # Raised when trying to convert between incompatible unit types.
    pass


def convert(fromUnit, toUnit, value):
    # If both units are the same, return the value unchanged.
    if fromUnit == toUnit:
        return float(value)

    temperature_units = ["Celsius", "Fahrenheit", "Kelvin"]
    distance_units = ["Miles", "Yards", "Meters"]

    # Temperature conversions
    if fromUnit in temperature_units and toUnit in temperature_units:
        # Convert everything to Celsius first.
        if fromUnit == "Celsius":
            base_value = value
        elif fromUnit == "Fahrenheit":
            base_value = (value - 32) * 5 / 9
        elif fromUnit == "Kelvin":
            base_value = value - 273.15

        # Convert from Celsius to the target unit.
        if toUnit == "Celsius":
            return float(base_value)
        elif toUnit == "Fahrenheit":
            return float((base_value * 9 / 5) + 32)
        elif toUnit == "Kelvin":
            return float(base_value + 273.15)

    # Distance conversions
    if fromUnit in distance_units and toUnit in distance_units:
        # Convert everything to Meters first.
        if fromUnit == "Meters":
            base_value = value
        elif fromUnit == "Miles":
            base_value = value * 1609.344
        elif fromUnit == "Yards":
            base_value = value * 0.9144

        # Convert from Meters to the target unit.
        if toUnit == "Meters":
            return float(base_value)
        elif toUnit == "Miles":
            return float(base_value / 1609.344)
        elif toUnit == "Yards":
            return float(base_value / 0.9144)

    # If units are not from the same category, raise the exception.
    raise ConversionNotPossible("Conversion between incompatible units is not possible.")