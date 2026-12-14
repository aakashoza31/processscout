import sand3d as s3d

LEFT = -32.02
RIGHT = 58.4
BOTTOM = -109.65
TOP = 9.2
PLATE_THICKNESS = 25.0
SMALL_HOLE_RADIUS = 1.5
PLATE_WIDTH = RIGHT - LEFT
PLATE_HEIGHT = TOP - BOTTOM
CENTER_X = (LEFT + RIGHT) / 2
CENTER_Y = (BOTTOM + TOP) / 2

# Source sketch hole centres, rounded to 0.01 mm and relative to the plate centre.
HOLE_CENTRES = [
    (-13.19, 46.67),
    (11.81, 36.67),
    (-38.19, 36.67),
    (11.12, 4.67),
    (31.81, -40.33),
    (-13.19, 8.17),
    (-13.19, -21.83),
]

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=HOLE_CENTRES[0])
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=HOLE_CENTRES[1])
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=HOLE_CENTRES[2])
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=HOLE_CENTRES[3])
s3d.hole(plate, 2 * 1.34, on=HOLE_CENTRES[4])
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=HOLE_CENTRES[5])
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=HOLE_CENTRES[6])