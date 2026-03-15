# conversions.py
# This file holds the 6 temperature conversion functions.


def convertCelsiusToKelvin(celsius):
    # Celsius to Kelvin
    return celsius + 273.15


def convertCelsiusToFahrenheit(celsius):
    # Celsius to Fahrenheit
    return (celsius * 9 / 5) + 32


def convertFahrenheitToCelsius(fahrenheit):
    # Fahrenheit to Celsius
    return (fahrenheit - 32) * 5 / 9


def convertFahrenheitToKelvin(fahrenheit):
    # Fahrenheit to Kelvin
    return (fahrenheit - 32) * 5 / 9 + 273.15


def convertKelvinToCelsius(kelvin):
    # Kelvin to Celsius
    return kelvin - 273.15


def convertKelvinToFahrenheit(kelvin):
    # Kelvin to Fahrenheit
    return (kelvin - 273.15) * 9 / 5 + 32