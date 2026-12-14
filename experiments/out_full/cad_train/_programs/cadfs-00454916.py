import sand3d as s3d

OUTER_WIDTH = 104
OUTER_DEPTH = 100
HOLE_RADIUS = 15
HOLE_DEPTH = 25

part = s3d.box("Part", OUTER_WIDTH, OUTER_WIDTH, OUTER_DEPTH)
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=part.face("bottom"))
