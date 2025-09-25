import sys


def apply_map(mapper, value):
    for dst, src, length in mapper:
        if value in range(src, src + length):
            return value - src + dst
    return value


if __name__ == "__main__":
    seeds = []
    seed_to_soil = []
    soil_to_fertilizer = []
    fertilizer_to_water = []
    water_to_light = []
    light_to_temperature = []
    temperature_to_humidity = []
    humidity_to_location = []

    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            if "seeds" in line:
                for sd in line.partition(":")[2].split():
                    seeds.append(int(sd))
                continue
            elif "seed-to-soil" in line:
                current_map = seed_to_soil
                continue
            elif "soil-to-fertilizer" in line:
                current_map = soil_to_fertilizer
                continue
            elif "fertilizer-to-water" in line:
                current_map = fertilizer_to_water
                continue
            elif "water-to-light" in line:
                current_map = water_to_light
                continue
            elif "light-to-temperature" in line:
                current_map = light_to_temperature
                continue
            elif "temperature-to-humidity" in line:
                current_map = temperature_to_humidity
                continue
            elif "humidity-to-location" in line:
                current_map = humidity_to_location
                continue
            elif not line:
                continue
            current_map.append(tuple(int(d) for d in line.split()))

    locations = []
    for sd in seeds:
        sd = apply_map(seed_to_soil, sd)
        sd = apply_map(soil_to_fertilizer, sd)
        sd = apply_map(fertilizer_to_water, sd)
        sd = apply_map(water_to_light, sd)
        sd = apply_map(light_to_temperature, sd)
        sd = apply_map(temperature_to_humidity, sd)
        sd = apply_map(humidity_to_location, sd)
        locations.append(sd)

    print(f"Solution {min(locations)}")
