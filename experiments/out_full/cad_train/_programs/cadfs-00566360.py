import sand3d as s3d

HALF_WIDTH = 63.5
HALF_TOP_WIDTH = 29.75
HALF_HEIGHT = 88.9
SIDE_Y = 48.55
PLATE_THICKNESS = 3.175
HOLE_RADIUS = 3.175

# Measured hole centers in the centered XY plate outline, rounded to 0.01 mm.
HOLE_CENTERS = [
    (-43.39, 57.74),
    (-35.24, 67.49),
    (35.24, 67.49),
    (43.39, 57.74),
    (35.24, -67.49),
    (43.39, -57.74),
    (-35.24, -67.49),
    (-43.39, -57.74),
]

plate = s3d.extrude("Plate", [(-HALF_TOP_WIDTH, HALF_HEIGHT), (HALF_TOP_WIDTH, HALF_HEIGHT), (HALF_WIDTH, SIDE_Y), (HALF_WIDTH, -SIDE_Y), (HALF_TOP_WIDTH, -HALF_HEIGHT), (-HALF_TOP_WIDTH, -HALF_HEIGHT), (-HALF_WIDTH, -SIDE_Y), (-HALF_WIDTH, SIDE_Y)], PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)