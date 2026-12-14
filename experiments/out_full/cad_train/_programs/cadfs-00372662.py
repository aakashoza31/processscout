import sand3d as s3d

OUTER_RADIUS = 10.8
BORE_RADIUS = 5
BODY_LENGTH = 30
BORE_DEPTH = 15
GROOVE_INNER_RADIUS = 8.25
GROOVE_PLANE_OFFSET = 2
GROOVE_DEPTH = 3.5
BOLT_CIRCLE_RADIUS = 8.25
BOLT_HOLE_RADIUS = 1.25
BOLT_HOLE_DEPTH = 3
BOLT_HOLE_COUNT = 6
SIDE_HOLE_RADIUS = 1.65
SIDE_HOLE_OFFSET = 6

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_LENGTH)
s3d.hole(body, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=body.face("bottom"))
groove = s3d.tube("Groove", 2 * (OUTER_RADIUS + 0.1), 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH)
groove = s3d.at(groove, z=BODY_LENGTH - GROOVE_PLANE_OFFSET - GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.hole(body, 2 * BOLT_HOLE_RADIUS, depth=BOLT_HOLE_DEPTH, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_CIRCLE_RADIUS).move(z=BODY_LENGTH))
side_tool = s3d.cylinder("Side hole tool", 2 * SIDE_HOLE_RADIUS, 4 * OUTER_RADIUS)
side_tool = s3d.at(side_tool, x=0, y=-SIDE_HOLE_OFFSET, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, side_tool)