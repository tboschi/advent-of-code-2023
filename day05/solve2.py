import sys


def add_zero(mapper):
    min_s = min(s for _, s, _ in mapper)
    if min_s == 0:
        return
    mapper.append((0, 0, min_s))


def range_intersect(r1, r2):
    s1, l1 = r1
    s2, l2 = r2
    s0 = max(s1, s2)
    return s0, min(s1 + l1, s2 + l2) - s0


def find(maps, index, ran):
    if index < 0:
        yield ran
    else:
        has_matched = False
        for d, s, l in sorted(maps[index]):
            start, length = range_intersect((d, l), ran)
            if length <= 0:
                continue
            has_matched = True
            for ran_match in find(maps, index - 1, (start + s - d, length)):
                yield ran_match[0] - s + d, ran_match[1]
        if not has_matched and index > 0:
            yield from find(maps, index - 1, ran)


def seeds_as_map(seeds):
    seed_ranges = []
    for s, l in zip(seeds[::2], seeds[1::2]):
        seed_ranges.append((s, s, l))
    return seed_ranges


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

    all_maps = (
        seeds_as_map(seeds),
        seed_to_soil,
        soil_to_fertilizer,
        fertilizer_to_water,
        water_to_light,
        light_to_temperature,
        temperature_to_humidity,
    )
    add_zero(humidity_to_location)
    min_loc = None
    for dst, src, length in sorted(humidity_to_location):
        ret = list(find(all_maps, len(all_maps) - 1, (src, length)))
        if min_loc is None:
            min_loc = min(ret)[0]
        else:
            min_loc = min(min_loc, min(ret)[0])

    print(f"Solution: {min_loc}")
