import sand3d as s3d

SQUARE_SIDE = 320.0
BODY_DEPTH = 250.0
FRONT_HOLE_RADIUS = 40.0
REAR_HOLE_RADIUS = 120.0
GUIDE_MID_RADIUS = 66.16
GUIDE_CONTROL_RADIUS = 2.0 * GUIDE_MID_RADIUS - (FRONT_HOLE_RADIUS + REAR_HOLE_RADIUS) / 2.0

body = s3d.box("SquareBody", SQUARE_SIDE, SQUARE_SIDE, BODY_DEPTH)
opening = s3d.loft("LoftedOpening",
    s3d.at(s3d.circle(2.0 * FRONT_HOLE_RADIUS), z=0),
    s3d.at(s3d.circle(2.0 * GUIDE_MID_RADIUS), z=BODY_DEPTH / 2.0),
    s3d.at(s3d.circle(2.0 * REAR_HOLE_RADIUS), z=BODY_DEPTH),
)
s3d.cut(body, opening)