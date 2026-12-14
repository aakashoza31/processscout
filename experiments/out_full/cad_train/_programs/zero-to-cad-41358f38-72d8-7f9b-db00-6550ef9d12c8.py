import sand3d as s3d

BODY_OUTER_RADIUS = 30.0
WALL_THICKNESS = 4.0
BODY_HEIGHT = 25.0
FINGER_EXTENSION = 15.0
FINGER_HEIGHT = 10.0
FINGER_START_OFFSET = 5.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DEPTH = 30.0

finger_base_z = BODY_HEIGHT - FINGER_START_OFFSET
finger_tip_z = finger_base_z + FINGER_HEIGHT
finger_outer_radius = BODY_OUTER_RADIUS + FINGER_EXTENSION
body = s3d.revolve("RevolvedBody", [
    (WALL_THICKNESS, 0),
    (WALL_THICKNESS, BODY_HEIGHT),
    (BODY_OUTER_RADIUS, BODY_HEIGHT),
    (BODY_OUTER_RADIUS, finger_base_z),
    (finger_outer_radius, finger_base_z),
    (finger_outer_radius, finger_tip_z),
    (BODY_OUTER_RADIUS, finger_tip_z),
    (BODY_OUTER_RADIUS, 0),
])
s3d.soften(body, FILLET_RADIUS, angle=1.0)