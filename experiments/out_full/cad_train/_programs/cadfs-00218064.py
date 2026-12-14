import sand3d as s3d

PLATE_WIDTH = 25.4
HALF_WIDTH = PLATE_WIDTH / 2
FLAT_HALF = 4.69
BOTTOM_Y = -196.97
BOTTOM_ARC_END_Y = -188.95
TOP_ARC_START_Y = 245.38
TOP_Y = 253.4
THICKNESS = 6.35
BOTTOM_RADIUS = BOTTOM_ARC_END_Y - BOTTOM_Y
TOP_RADIUS = TOP_Y - TOP_ARC_START_Y
Y_CENTER = (BOTTOM_Y + TOP_Y) / 2
SMALL_DIAMETER = 3.0
LARGE_DIAMETER = 6.0

# Hole locations (x, y) are irregular plate coordinates relative to its centred bounding box, rounded to 0.01 mm.
HOLES_SMALL = [(0, -113.67), (-0.44, -59.27), (0, -1.66), (0, 30.34), (0, -139.07), (0, -43.67), (0, 182.74), (0, 110.34)]
HOLES_LARGE = [(0, 215.30), (0, -208.30), (0, 83.87)]

plate = s3d.extrude("Plate", s3d.poly([
    (-FLAT_HALF, BOTTOM_Y - Y_CENTER), (FLAT_HALF, BOTTOM_Y - Y_CENTER),
    s3d.arc((FLAT_HALF, BOTTOM_ARC_END_Y - Y_CENTER), BOTTOM_RADIUS, start=-90, end=0),
    (HALF_WIDTH, TOP_ARC_START_Y - Y_CENTER),
    s3d.arc((FLAT_HALF, TOP_ARC_START_Y - Y_CENTER), TOP_RADIUS, start=0, end=90),
    (-FLAT_HALF, TOP_Y - Y_CENTER),
    s3d.arc((-FLAT_HALF, TOP_ARC_START_Y - Y_CENTER), TOP_RADIUS, start=90, end=180),
    (-HALF_WIDTH, BOTTOM_ARC_END_Y - Y_CENTER),
    s3d.arc((-FLAT_HALF, BOTTOM_ARC_END_Y - Y_CENTER), BOTTOM_RADIUS, start=180, end=270),
]), THICKNESS)
s3d.hole(plate, SMALL_DIAMETER, on=HOLES_SMALL)
s3d.hole(plate, LARGE_DIAMETER, on=HOLES_LARGE)