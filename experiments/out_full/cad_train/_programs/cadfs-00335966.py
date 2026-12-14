import sand3d as s3d

LENGTH = 121.0
HEIGHT = 57.0
DEPTH = 54.0
CUT_START_X = 22.0
CUT_END_X = 121.0
CUT_END_HEIGHT = 22.0
CUT_DEPTH = 25.0
HOLE_RADIUS = 7.0

part = s3d.box("Part", LENGTH, HEIGHT, DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, on=[(44.0 - LENGTH / 2, 41.0 - HEIGHT / 2), (77.0 - LENGTH / 2, 12.0 - HEIGHT / 2)])
slope_profile = s3d.poly([(CUT_START_X - LENGTH / 2, DEPTH), (CUT_END_X - LENGTH / 2, CUT_END_HEIGHT), (CUT_END_X - LENGTH / 2, DEPTH)])
cutter = s3d.extrude("Slope removal", slope_profile, CUT_DEPTH)
cutter = s3d.at(cutter, y=HEIGHT / 2, rx=90)
s3d.cut(part, cutter)