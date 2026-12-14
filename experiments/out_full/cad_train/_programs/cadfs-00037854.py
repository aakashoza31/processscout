import sand3d as s3d

RADIUS = 2.5
LENGTH = 214.27
GROOVE_INNER_RADIUS_COORDINATE = -1.71
GROOVE_WIDTH = 16.53
FIRST_GROOVE_START = 0.0
SECOND_GROOVE_START = 137.2
THIRD_GROOVE_START = 197.75

part = s3d.cylinder("Part", RADIUS * 2, LENGTH)
cutter_width = RADIUS + 1.0 + GROOVE_INNER_RADIUS_COORDINATE
cutter_depth = RADIUS * 2 + 2.0
cutter_x = (-RADIUS - 1.0 + GROOVE_INNER_RADIUS_COORDINATE) / 2.0
cutter = s3d.box("GrooveCutter", cutter_width, cutter_depth, GROOVE_WIDTH)
cutters = [
    s3d.at(s3d.copy(cutter), x=cutter_x, z=FIRST_GROOVE_START),
    s3d.at(s3d.copy(cutter), x=cutter_x, z=SECOND_GROOVE_START),
    s3d.at(cutter, x=cutter_x, z=THIRD_GROOVE_START),
]
s3d.cut(part, cutters)