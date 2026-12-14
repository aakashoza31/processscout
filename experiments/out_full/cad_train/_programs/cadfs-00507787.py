import sand3d as s3d

OUTER_RADIUS = 54.65
INNER_RADIUS = 28.3
BODY_DEPTH = 125
HOLE_RADIUS = 9.97
HOLE_DEPTH = 25
HOLE_HEIGHT = 69.05
OUTER_SIDES = 6
INNER_SIDES = 5

body = s3d.at(s3d.extrude("Body", s3d.polygon(OUTER_SIDES, 2 * OUTER_RADIUS), BODY_DEPTH), rz=90)
inner_tool = s3d.at(s3d.extrude("Inner pentagon cutter", s3d.polygon(INNER_SIDES, 2 * INNER_RADIUS), BODY_DEPTH + 2), rz=180, z=-1)
s3d.cut(body, inner_tool)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((OUTER_RADIUS * 0.866, 0, HOLE_HEIGHT), normal=(1, 0, 0)))