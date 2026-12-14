import sand3d as s3d

OUTER_WIDTH = 32.0
OUTER_HEIGHT = 32.0
DEPTH = 30.0
FRONT_OPENING = 26.0
FRONT_CUT_DEPTH = 25.0
SIDE_OPENING = 26.0
SIDE_CUT_DEPTH = 25.0
SMALL_OPENING = 10.0

part = s3d.box("Part", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
s3d.at(part, z=0)
front_cutter = s3d.at(s3d.box("Front opening", FRONT_OPENING, FRONT_OPENING, FRONT_CUT_DEPTH), z=0)
side_cutter = s3d.at(s3d.box("Side opening", SIDE_CUT_DEPTH, SIDE_OPENING, SIDE_OPENING), z=2)
small_cutter = s3d.at(s3d.box("Small opening", DEPTH + 2.0, SMALL_OPENING, SMALL_OPENING), y=OUTER_HEIGHT / 2.0, z=4)
s3d.cut(part, front_cutter, side_cutter, small_cutter)
s3d.at(part, z=15)
