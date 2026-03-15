# tests.py
# This file holds all tests for the assignment.

import conversions
from conversions_refactored import convert, ConversionNotPossible


# Part I / II / III temperature tests

def testCelsiusToKelvin():
    print("\nTesting convertCelsiusToKelvin")

    test_cases = [
        (0, 273.15),
        (100, 373.15),
        (-273.15, 0),
        (300, 573.15),
        (25, 298.15)
    ]

    for celsius, expected in test_cases:
        result = conversions.convertCelsiusToKelvin(celsius)
        print(f"Checking {celsius} Celsius -> {result} Kelvin (expected {expected})")
        assert round(result, 2) == round(expected, 2)


def testCelsiusToFahrenheit():
    print("\nTesting convertCelsiusToFahrenheit")

    test_cases = [
        (0, 32),
        (100, 212),
        (-40, -40),
        (300, 572),
        (25, 77)
    ]

    for celsius, expected in test_cases:
        result = conversions.convertCelsiusToFahrenheit(celsius)
        print(f"Checking {celsius} Celsius -> {result} Fahrenheit (expected {expected})")
        assert round(result, 2) == round(expected, 2)


def testFahrenheitToCelsius():
    print("\nTesting convertFahrenheitToCelsius")

    test_cases = [
        (32, 0),
        (212, 100),
        (-40, -40),
        (572, 300),
        (77, 25)
    ]

    for fahrenheit, expected in test_cases:
        result = conversions.convertFahrenheitToCelsius(fahrenheit)
        print(f"Checking {fahrenheit} Fahrenheit -> {result} Celsius (expected {expected})")
        assert round(result, 2) == round(expected, 2)


def testFahrenheitToKelvin():
    print("\nTesting convertFahrenheitToKelvin")

    test_cases = [
        (32, 273.15),
        (212, 373.15),
        (-459.67, 0),
        (572, 573.15),
        (77, 298.15)
    ]

    for fahrenheit, expected in test_cases:
        result = conversions.convertFahrenheitToKelvin(fahrenheit)
        print(f"Checking {fahrenheit} Fahrenheit -> {result} Kelvin (expected {expected})")
        assert round(result, 2) == round(expected, 2)


def testKelvinToCelsius():
    print("\nTesting convertKelvinToCelsius")

    test_cases = [
        (273.15, 0),
        (373.15, 100),
        (0, -273.15),
        (573.15, 300),
        (298.15, 25)
    ]

    for kelvin, expected in test_cases:
        result = conversions.convertKelvinToCelsius(kelvin)
        print(f"Checking {kelvin} Kelvin -> {result} Celsius (expected {expected})")
        assert round(result, 2) == round(expected, 2)


def testKelvinToFahrenheit():
    print("\nTesting convertKelvinToFahrenheit")

    test_cases = [
        (273.15, 32),
        (373.15, 212),
        (0, -459.67),
        (573.15, 572),
        (298.15, 77)
    ]

    for kelvin, expected in test_cases:
        result = conversions.convertKelvinToFahrenheit(kelvin)
        print(f"Checking {kelvin} Kelvin -> {result} Fahrenheit (expected {expected})")
        assert round(result, 2) == round(expected, 2)


# Part IV refactored tests

def testRefactoredTemperatureConversions():
    print("\nTesting refactored temperature conversions")

    test_cases = [
        ("Celsius", "Kelvin", 0, 273.15),
        ("Celsius", "Fahrenheit", 100, 212),
        ("Fahrenheit", "Celsius", 32, 0),
        ("Fahrenheit", "Kelvin", 77, 298.15),
        ("Kelvin", "Celsius", 273.15, 0),
        ("Kelvin", "Fahrenheit", 373.15, 212)
    ]

    for from_unit, to_unit, value, expected in test_cases:
        result = convert(from_unit, to_unit, value)
        print(f"Checking {value} {from_unit} -> {result} {to_unit} (expected {expected})")
        assert round(result, 2) == round(expected, 2)


def testRefactoredDistanceConversions():
    print("\nTesting refactored distance conversions")

    test_cases = [
        ("Miles", "Yards", 1, 1760),
        ("Miles", "Meters", 1, 1609.344),
        ("Yards", "Miles", 1760, 1),
        ("Yards", "Meters", 1, 0.9144),
        ("Meters", "Miles", 1609.344, 1),
        ("Meters", "Yards", 0.9144, 1)
    ]

    for from_unit, to_unit, value, expected in test_cases:
        result = convert(from_unit, to_unit, value)
        print(f"Checking {value} {from_unit} -> {result} {to_unit} (expected {expected})")
        assert round(result, 4) == round(expected, 4)


def testSameUnitConversions():
    print("\nTesting same-unit conversions")

    test_cases = [
        ("Celsius", "Celsius", 25, 25),
        ("Fahrenheit", "Fahrenheit", 77, 77),
        ("Kelvin", "Kelvin", 300, 300),
        ("Miles", "Miles", 5, 5),
        ("Yards", "Yards", 20, 20),
        ("Meters", "Meters", 100, 100)
    ]

    for from_unit, to_unit, value, expected in test_cases:
        result = convert(from_unit, to_unit, value)
        print(f"Checking {value} {from_unit} -> {result} {to_unit} (expected {expected})")
        assert round(result, 4) == round(expected, 4)


def testInvalidConversions():
    print("\nTesting invalid conversions")

    test_cases = [
        ("Celsius", "Meters", 100),
        ("Miles", "Kelvin", 5),
        ("Yards", "Fahrenheit", 10)
    ]

    for from_unit, to_unit, value in test_cases:
        print(f"Checking invalid conversion: {value} {from_unit} -> {to_unit}")
        try:
            convert(from_unit, to_unit, value)
            assert False
        except ConversionNotPossible:
            print("Correctly raised ConversionNotPossible")


if __name__ == "__main__":
    testCelsiusToKelvin()
    testCelsiusToFahrenheit()
    testFahrenheitToCelsius()
    testFahrenheitToKelvin()
    testKelvinToCelsius()
    testKelvinToFahrenheit()

    testRefactoredTemperatureConversions()
    testRefactoredDistanceConversions()
    testSameUnitConversions()
    testInvalidConversions()

    print("\nAll tests passed.")