from units import * 

def find_the_category_of_unit(unit : str):
    if unit in length_units:
        return "length"
    elif unit in weight_units:
        return "weight"
    elif unit in temperature_units:
        return "temperature"
    elif unit in volume_units:
        return "volume"
    elif unit in speed_units:
        return "speed"
    elif unit in area_units:
        return "area"
    elif unit in time_units:
        return "time"
    elif unit in data_units:
        return "data"
    else:
        raise Exception("unit isn't valid")
