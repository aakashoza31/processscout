import sand3d as s3d

HALF_SIDE = 304.8
SIDE_LENGTH = 2 * HALF_SIDE
PLATE_DEPTH = 12.7
HOLE_RADIUS = 60.0
UPPER_HOLE_OFFSET = 76.2
LOWER_HOLE_OFFSET = -85.4

plate = s3d.box("Plate", SIDE_LENGTH, PLATE_DEPTH, SIDE_LENGTH)
hole_frames = [
    s3d.Frame((0, 0, HALF_SIDE + UPPER_HOLE_OFFSET), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((0, 0, HALF_SIDE + LOWER_HOLE_OFFSET), normal=(0, -1, 0), up=(0, 0, 1)),
]
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_frames)