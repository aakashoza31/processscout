import sand3d as s3d

LENGTH = 174.625
HEIGHT = 98.425
THICKNESS = 12.7
MIRROR_LENGTH = 2 * LENGTH
SETBACK = THICKNESS
Y1 = 6.36
Y2 = 9.525
Y3 = 22.225
Y4 = 25.39
Y5 = 38.11
Y6 = 41.275
Y7 = 53.975
Y8 = 57.14
Y9 = 69.86
Y10 = 73.025
Y11 = 85.725
Y12 = 88.89

# Mirrored end teeth use the source's repeated stepped perimeter ordinates.
profile = s3d.poly([
    (SETBACK, 0),
    (MIRROR_LENGTH - SETBACK, 0),
    (MIRROR_LENGTH, Y1),
    (MIRROR_LENGTH, Y4),
    (MIRROR_LENGTH - SETBACK, Y3),
    (MIRROR_LENGTH - SETBACK, Y6),
    (MIRROR_LENGTH, Y5),
    (MIRROR_LENGTH, Y8),
    (MIRROR_LENGTH - SETBACK, Y7),
    (MIRROR_LENGTH - SETBACK, Y10),
    (MIRROR_LENGTH, Y9),
    (MIRROR_LENGTH, Y12),
    (MIRROR_LENGTH - SETBACK, Y11),
    (MIRROR_LENGTH - SETBACK, HEIGHT),
    (SETBACK, HEIGHT),
    (SETBACK, Y11),
    (0, Y12),
    (0, Y9),
    (SETBACK, Y10),
    (SETBACK, Y7),
    (0, Y8),
    (0, Y5),
    (SETBACK, Y6),
    (SETBACK, Y3),
    (0, Y4),
    (0, Y1),
])
plate = s3d.extrude("Mirrored toothed plate", profile, THICKNESS)
plate = s3d.at(plate, x=-LENGTH, y=-HEIGHT / 2)