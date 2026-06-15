length_units = ["meter", "kilometer", "centimeter", "millimeter", "mile", "yard", "foot", "inch", "nautical mile"]
weight_units = ["kilogram", "gram", "milligram", "metric ton", "pound", "ounce", "stone"]
temperature_units = ["celsius", "fahrenheit", "kelvin"]
volume_units = ["liter", "milliliter", "cubic meter", "gallon", "quart", "pint", "fluid ounce", "tablespoon", "teaspoon"]
speed_units = ["m/s", "km/h", "mph", "knot", "ft/s"]
area_units = ["square meter", "square kilometer", "square centimeter", "hectare", "acre", "square foot", "square inch", "square mile"]
time_units = ["second", "millisecond", "minute", "hour", "day", "week", "month", "year"]
data_units = ["bit", "byte", "kilobyte", "megabyte", "gigabyte", "terabyte", "petabyte"]


all_units = length_units + weight_units + temperature_units + volume_units + speed_units + area_units + data_units + time_units

to_meter = {
    "meter": 1,
    "kilometer": 1000,
    "centimeter": 0.01,
    "millimeter": 0.001,
    "mile": 1609.344,
    "yard": 0.9144,
    "foot": 0.3048,
    "inch": 0.0254,
    "nautical mile": 1852,
}

to_kilogram = {
    "kilogram": 1,
    "gram": 0.001,
    "milligram": 0.000001,
    "metric ton": 1000,
    "pound": 0.453592,
    "ounce": 0.0283495,
    "stone": 6.35029,
}

from_celsius = {
        "celsius": lambda x: x,
        "fahrenheit": lambda x: x * 9/5 + 32,
        "kelvin": lambda x: x + 273.15,
    }


to_celsius = {
    "celsius": lambda x: x,
    "fahrenheit": lambda x: (x - 32) * 5/9,
    "kelvin": lambda x: x - 273.15,
}

to_liter = {
    "liter": 1,
    "milliliter": 0.001,
    "cubic meter": 1000,
    "gallon": 3.78541,
    "quart": 0.946353,
    "pint": 0.473176,
    "fluid ounce": 0.0295735,
    "tablespoon": 0.0147868,
    "teaspoon": 0.00492892,
}

to_square_meter = {
    "square meter": 1,
    "square kilometer": 1000000,
    "square centimeter": 0.0001,
    "hectare": 10000,
    "acre": 4046.86,
    "square foot": 0.092903,
    "square inch": 0.00064516,
    "square mile": 2589988,
}

to_ms = {
    "m/s": 1,
    "km/h": 0.277778,
    "mph": 0.44704,
    "knot": 0.514444,
    "ft/s": 0.3048,
}

to_second = {
    "second": 1,
    "millisecond": 0.001,
    "minute": 60,
    "hour": 3600,
    "day": 86400,
    "week": 604800,
    "month": 2592000,
    "year": 31536000,
}

to_bit = {
    "bit": 1,
    "byte": 8,
    "kilobyte": 8192,
    "megabyte": 8388608,
    "gigabyte": 8589934592,
    "terabyte": 8796093022208,
    "petabyte": 9007199254740992,
}