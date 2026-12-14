import sand3d as s3d
OUTER_DIAMETER = 80.0
RIM_WIDTH = 12.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING_ANGLE = 90.0
NOTCH_WIDTH = 5.0
NOTCH_HEIGHT = 3.0
body = s3d.cylinder("body", OUTER_DIAMETER, RIM_WIDTH)
s3d.fillet(body, FILLET_RADIUS, edges="all")
s3d.pocket(body, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=RIM_WIDTH - WALL_THICKNESS, on=body.face("bottom"))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))
notches = s3d.extrude("notch", s3d.rect(NOTCH_WIDTH, RIM_WIDTH), RIM_WIDTH)
notches = s3d.at(notches, x=OUTER_DIAMETER / 2 - NOTCH_WIDTH / 2, z=0)
s3d.cut(body, s3d.at(notches), s3d.transform(s3d.copy(notches), rz=180))