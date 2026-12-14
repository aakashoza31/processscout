import sand3d as s3d
import math
OUTER_RADIUS = 30.0
INNER_RADIUS = 12.0
BODY_HEIGHT = 40.0
DRAFT_ANGLE_DEG = 5.0
PIN_DIAMETER = 6.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 3.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
MOUNT_HOLE_SPACING = 15.0
body = s3d.extrude("Body", s3d.circle(OUTER_RADIUS * 2), BODY_HEIGHT, taper=DRAFT_ANGLE_DEG)
s3d.hole(body, INNER_RADIUS * 2)
s3d.soften(body, FILLET_RADIUS, angle=30)
groove_tool = s3d.at(s3d.cylinder("Groove tool", (OUTER_RADIUS - GROOVE_DEPTH / 2) * 2, GROOVE_WIDTH), z=BODY_HEIGHT / 2 - GROOVE_WIDTH / 2)
s3d.cut(body, groove_tool)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, MOUNT_HOLE_SPACING))