import sand3d as s3d

LEFT_X = -31.18
RIGHT_X = -13.47
BOTTOM_Y = 20.96
TOP_Y = 35.58
EXTRUSION_DEPTH = 25.0
HOLE_RADIUS = 1.5

PART_WIDTH = RIGHT_X - LEFT_X
PART_HEIGHT = TOP_Y - BOTTOM_Y

# The three measured hole centres relative to the centred outline, rounded to 0.01 mm.
HOLE_CENTRES = [(-2.36, 2.31), (2.14, 2.13), (-0.27, -1.67)]

part = s3d.box("Part", PART_WIDTH, PART_HEIGHT, EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, on=HOLE_CENTRES)