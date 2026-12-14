import sand3d as s3d

HALF_WIDTH = 25.4
TOP_HALF_WIDTH = 14.98
TOP_Y = 10.16
BOTTOM_Y = -20.32
BOTTOM_HALF_WIDTH = 24.765
SIDE_Y_TOP = -0.263
CORNER_OFFSET = 0.186
BEVEL_INNER_X = 15.43
BEVEL_INNER_Y = 9.97
UPPER_THICKNESS = 4.064
LOWER_DEPTH = 15.24
ARC_RADIUS = 0.635

# Sketch outline translated upward by a quarter of its total Y span.
Y_SHIFT = -BOTTOM_Y / 4
upper_profile = s3d.poly([
    (-TOP_HALF_WIDTH, TOP_Y + Y_SHIFT), (TOP_HALF_WIDTH, TOP_Y + Y_SHIFT),
    (BEVEL_INNER_X, BEVEL_INNER_Y + Y_SHIFT),
    s3d.arc(center=(BOTTOM_HALF_WIDTH, Y_SHIFT), r=ARC_RADIUS, start=135, end=180),
    (HALF_WIDTH, BOTTOM_Y + ARC_RADIUS + Y_SHIFT),
    s3d.arc(center=(BOTTOM_HALF_WIDTH, BOTTOM_Y + ARC_RADIUS + Y_SHIFT), r=ARC_RADIUS, start=0, end=-90),
    (-BOTTOM_HALF_WIDTH, BOTTOM_Y + Y_SHIFT),
    s3d.arc(center=(-BOTTOM_HALF_WIDTH, BOTTOM_Y + ARC_RADIUS + Y_SHIFT), r=ARC_RADIUS, start=-90, end=-180),
    (-HALF_WIDTH, SIDE_Y_TOP + Y_SHIFT),
    s3d.arc(center=(-BOTTOM_HALF_WIDTH, Y_SHIFT), r=ARC_RADIUS, start=180, end=135),
    (-BEVEL_INNER_X, BEVEL_INNER_Y + Y_SHIFT),
])
upper = s3d.at(s3d.extrude("UpperProfile", upper_profile, UPPER_THICKNESS), z=LOWER_DEPTH - UPPER_THICKNESS)
lower = s3d.at(s3d.extrude("LowerProfile", s3d.rect(2 * HALF_WIDTH, SIDE_Y_TOP - BOTTOM_Y), LOWER_DEPTH), y=(SIDE_Y_TOP + BOTTOM_Y) / 2 + Y_SHIFT)
s3d.join(upper, lower)
