import sand3d as s3d

PLATE_THICKNESS = 5.0
HALF_WIDTH = 9.45
BOTTOM_Y = -35.975
TOP_Y = 26.525
TOP_RADIUS = 9.45
SMALL_HOLE_DIAMETER = 4.95
LARGE_HOLE_DIAMETER = 6.0
SMALL_HOLE_Y = -25.975
LARGE_HOLE_Y = 26.525

plate = s3d.extrude("Plate", s3d.poly([
    (-HALF_WIDTH, BOTTOM_Y),
    (5.95, BOTTOM_Y),
    s3d.arc(through=(9.4, -33. ,), to=(HALF_WIDTH, -30.04)),
    (HALF_WIDTH, TOP_Y),
    s3d.arc(center=(0, TOP_Y), r=TOP_RADIUS, start=0, end=180),
]), PLATE_THICKNESS)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(0, SMALL_HOLE_Y))
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=(0, LARGE_HOLE_Y))