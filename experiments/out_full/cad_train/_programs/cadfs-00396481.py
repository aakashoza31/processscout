import sand3d as s3d

WIDTH = 57.15
HEIGHT = 44.45
DEPTH = 25.4
PARTIAL_CUT_DEPTH = 12.7
SLOPE_START_X = 19.05
SLOPE_END_X = 44.45
HOLE_CENTER_X = 30.39
HOLE_CENTER_Y = 24.6
HOLE_RADIUS = 9.57

part = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), DEPTH)
cut_profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2), (SLOPE_START_X - WIDTH / 2, HEIGHT / 2), (SLOPE_END_X - WIDTH / 2, -HEIGHT / 2)])
cutter = s3d.at(s3d.extrude("SlopedCut", cut_profile, PARTIAL_CUT_DEPTH), z=DEPTH - PARTIAL_CUT_DEPTH)
s3d.cut(part, cutter)
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_CENTER_X - WIDTH / 2, HOLE_CENTER_Y - HEIGHT / 2, 0)))