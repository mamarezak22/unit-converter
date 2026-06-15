from units import *
from helpers import find_the_category_of_unit

class Converter:
    def __init__(self,
                 from_unit,
                 to_unit,
                 value) -> None:
        self.from_unit = from_unit
        self.to_unit = to_unit
        self.value = value
    
    def run(self):
        if not self.from_unit in all_units or not self.to_unit in all_units:
            raise Exception("the units aren't valid.")
        if find_the_category_of_unit(self.from_unit) != find_the_category_of_unit(self.to_unit):
            raise Exception("units aren't in the same unit category.")
        
        self.category = find_the_category_of_unit(self.from_unit)

        match self.category:
            case "length":
                return self.value * to_meter[self.from_unit] / to_meter[self.to_unit]
            case "weight" :
                return self.value * to_kilogram[self.from_unit] / to_kilogram[self.to_unit]
            case "temperature":
                in_celsius = to_celsius[self.from_unit](self.value)
                return from_celsius[self.to_unit](in_celsius)
            case "volume":
                return self.value * to_liter[self.from_unit] / to_liter[self.to_unit]
            case "speed":
                return self.value * to_ms[self.from_unit] / to_ms[self.to_unit]
            case "area":
                return self.value * to_square_meter[self.from_unit] / to_square_meter[self.to_unit]
            case "time":
                return self.value * to_second[self.from_unit] / to_second[self.to_unit]
            case "data":
                return self.value * to_bit[self.from_unit] / to_bit[self.to_unit]
    