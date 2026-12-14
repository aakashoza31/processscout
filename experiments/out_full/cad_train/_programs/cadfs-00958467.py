import sand3d as s3d

OUTER_RADIUS = 30
BODY_HEIGHT = 20
RAISED_RADIUS = 20.574
RAISED_HEIGHT = 3
BOLT_CIRCLE_COORDINATE = 17.68
BOLT_HOLE_RADIUS = 6 / 2
CENTER_HOLE_RADIUS = 10 / 2
CROSS_HOLE_RADIUS = 5 / 2
CROSS_HOLE_Z = -10
CUT_LENGTH = 100

body = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_HEIGHT)
pad = s3d.at(s3d.cylinder("Raised pad", RAISED_RADIUS * 2, RAISED_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, pad)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, on=s3d.grid(2, 2, BOLT_CIRCLE_COORDINATE * 2, BOLT_CIRCLE_COORDINATE * 2))
s3d.hole(body, CENTER_HOLE_RADIUS * 2)
cross_tool = s3d.at(s3d.cylinder("Cross hole tool", CROSS_HOLE_RADIUS * 2, CUT_LENGTH), x=0, y=0, z=CROSS_HOLE_Z + 25, rx=90)
s3d.cut(body, cross_tool)