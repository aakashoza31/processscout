import sand3d as s3d

FLANGE_RADIUS = 5.75
FLANGE_LENGTH = 3.0
BODY_START = 6.0
BODY_END = 18.5
BODY_RADIUS = 4.5
BULGE_RADIUS = 5.75
BULGE_START = 8.0
BULGE_END = 11.5
HOLE_WIDTH = 7.0
HOLE_HEIGHT = 3.0

profile = s3d.poly([
    (0, 0),
    (FLANGE_RADIUS, 0),
    (FLANGE_RADIUS, BULGE_START),
    s3d.spline([(BULGE_RADIUS, BULGE_START), (BODY_RADIUS, BULGE_END)], tangents=((0, 1), (0, 1))),
    (BODY_RADIUS, BODY_END),
    (0, BODY_END),
])
body = s3d.revolve("RevolvedBody", profile)
bridge = s3d.at(s3d.box("Bridge", BULGE_RADIUS * 2, BULGE_RADIUS * 2, BODY_START - FLANGE_LENGTH), z=FLANGE_LENGTH)
s3d.join(body, bridge)
opening = s3d.at(s3d.box("AxialOpening", HOLE_WIDTH, HOLE_HEIGHT, BODY_END), z=0)
s3d.cut(body, opening)