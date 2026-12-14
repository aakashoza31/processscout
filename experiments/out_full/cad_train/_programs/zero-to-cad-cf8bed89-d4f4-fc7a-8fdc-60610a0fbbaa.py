import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
HEIGHT = 20.0
CENTRAL_HOLE_DIA = 8.0
VENT_WIDTH = 6.0
VENT_HEIGHT = 10.0
VENT_DEPTH = WALL_THICKNESS + 0.5
MOUNT_WIDTH = 40.0
MOUNT_DEPTH = 30.0
MOUNT_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
FILLET_RADIUS = 1.5

body = s3d.cylinder("Knob", 2 * OUTER_RADIUS, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity cutter", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
flange = s3d.at(s3d.extrude("Mounting flange", s3d.rect(MOUNT_WIDTH, MOUNT_DEPTH, chamfer=CHAMFER_SIZE), MOUNT_THICKNESS), z=-MOUNT_THICKNESS)
s3d.join(body, flange)
s3d.hole(body, CENTRAL_HOLE_DIA)
vent = s3d.at(s3d.box("Vent cutter", VENT_DEPTH + WALL_THICKNESS / 10, VENT_WIDTH, VENT_HEIGHT), x=OUTER_RADIUS - VENT_DEPTH + (VENT_DEPTH - WALL_THICKNESS / 10) / 2, z=HEIGHT / 2 - VENT_HEIGHT / 2)
s3d.cut(body, vent)