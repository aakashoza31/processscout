import sand3d as s3d

HALF_WIDTH = 33.02
TOP_Y = 33.02
BOTTOM_Y = -20.32
SIDE_EXTENSION = 35.56
UPPER_CHAMFER_Y = 20.447
UPPER_EXTENSION_Y = 17.907
LOWER_EXTENSION_Y = -15.113
LOWER_CHAMFER_Y = -17.653
PLATE_THICKNESS = 1.588
HOLE_RADIUS = 0.6665

# Outline vertices relative to the plate's bounding-box centre, rounded to 0.01 mm.
outline_points = [(-34.29, -26.67), (31.75, -26.67), (31.75, -24.00), (34.29, -21.46), (34.29, 11.56), (31.75, 14.10), (31.75, 26.67), (-34.29, 26.67)]
# Through-hole centres relative to the plate's bounding-box centre, rounded to 0.01 mm.
hole_centres = [(-33.06, -25.60), (30.25, -25.34), (16.30, 0.11), (29.57, 24.73), (-33.06, 25.56)]

plate = s3d.extrude("plate", s3d.poly(outline_points), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_centres)