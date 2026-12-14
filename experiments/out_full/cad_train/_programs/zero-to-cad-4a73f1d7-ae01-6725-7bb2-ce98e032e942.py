import sand3d as s3d

CUSHION_LENGTH = 80.0
CUSHION_WIDTH = 50.0
CUSHION_HEIGHT = 20.0
WALL_THICKNESS = 4.0
PIN_DIAMETER = 6.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 8.0
RIM_FILLET_RADIUS = 2.0
VENT_HOLE_DIAMETER = 4.0
VENT_SPACING = 15.0
VENT_OFFSET = 5.0

body = s3d.extrude("cushion_body", s3d.poly([
    (-CUSHION_LENGTH / 2, -CUSHION_WIDTH / 2 - 2),
    (-CUSHION_LENGTH / 2, CUSHION_WIDTH / 2 - WALL_THICKNESS - 2),
    s3d.arc(through=(0, CUSHION_WIDTH / 2 + WALL_THICKNESS - 2), to=(CUSHION_LENGTH / 2, CUSHION_WIDTH / 2 - WALL_THICKNESS - 2)),
    (CUSHION_LENGTH / 2, -CUSHION_WIDTH / 2 - 2),
]), CUSHION_HEIGHT)
s3d.hole(body, PIN_DIAMETER, on=(0, -2))
s3d.pocket(body, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=body.face("top").move(y=-2))
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.grid(5, 1, VENT_SPACING).move(x=-5, y=-2).turn(rx=90), depth=CUSHION_WIDTH)
s3d.fillet(body, RIM_FILLET_RADIUS, edges="side")