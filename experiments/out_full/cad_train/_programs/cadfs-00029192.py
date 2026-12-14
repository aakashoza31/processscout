import sand3d as s3d

LENGTH = 120.0
WIDTH = 80.0
HEIGHT = 20.0
CORNER_RADIUS = 12.0
EDGE_RADIUS = 3.0
GROOVE_COUNT = 5
GROOVE_SPACING = 14.0
GROOVE_RADIUS = 3.0
GROOVE_DEPTH = 2.0
GROOVE_LENGTH = LENGTH + 20.0

part = s3d.extrude("Part", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), HEIGHT)
s3d.fillet(part, CORNER_RADIUS, edges="top bottom")
cutter = s3d.cylinder("Groove cutter", GROOVE_RADIUS * 2, GROOVE_LENGTH)
cutters = s3d.at(cutter, on=s3d.grid(GROOVE_COUNT, 1, GROOVE_SPACING).move(y=GROOVE_LENGTH / 2, z=HEIGHT + GROOVE_RADIUS - GROOVE_DEPTH), rx=90)
s3d.cut(part, cutters)