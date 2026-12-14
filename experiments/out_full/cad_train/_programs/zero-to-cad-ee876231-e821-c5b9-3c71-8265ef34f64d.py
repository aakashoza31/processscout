import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
BRACKET_THICKNESS = 10.0
BRACKET_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
HOLE_COUNT = 4
CHAMFER_DIST = 1.0

profile = s3d.poly([(INNER_RADIUS, 0), (INNER_RADIUS, BRACKET_HEIGHT), s3d.spline([(INNER_RADIUS, BRACKET_HEIGHT), (35, BRACKET_HEIGHT + BRACKET_THICKNESS), (OUTER_RADIUS, BRACKET_HEIGHT)], tangents=((0, 1), (0, -1))), (OUTER_RADIUS, 0)])
base = s3d.revolve("Bracket", profile)
tool = s3d.at(s3d.cylinder("radial hole tool", HOLE_DIAMETER, BRACKET_THICKNESS * 2), ry=90)
s3d.cut(base, s3d.at(tool, on=s3d.ring(HOLE_COUNT, 35)))
s3d.chamfer(base, CHAMFER_DIST, angle=30)
