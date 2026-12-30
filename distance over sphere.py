"""Great-circle distance between two coordinates on a sphere."""

import math

# Latitude and longitude in decimal degrees.
start = [90, 0]
end = [0, 0]

rearth = 6.3781 * 10**6  # radius of the earth (m)

# Measure the first angle relative to the north pole.
pointOne = [math.radians(start[0] - 90), math.radians(start[1])]
pointTwo = [math.radians(end[0] - 90), math.radians(end[1])]


def _unit_vector(position):
    angle, longitude = position
    radius = math.sin(angle)
    return (radius * math.cos(longitude), radius * math.sin(longitude),
            math.cos(angle))


def domath(posstart, posend):
    """Return the great-circle distance in metres for two positions in radians."""
    v1 = _unit_vector(posstart)
    v2 = _unit_vector(posend)

    # For unit vectors, these lengths are 2 sin(angle/2) and 2 cos(angle/2).
    # atan2 retains small separations even when the dot product rounds to 1.
    chord = math.sqrt(sum((a - b) ** 2 for a, b in zip(v1, v2)))
    opposite_chord = math.sqrt(sum((a + b) ** 2 for a, b in zip(v1, v2)))
    return 2 * rearth * math.atan2(chord, opposite_chord)


if __name__ == '__main__':
    distance = domath(pointOne, pointTwo)
    print('Distance from: ' + str(start) + ' till: ' + str(end))
    print(str(distance / 1000) + ' km')
