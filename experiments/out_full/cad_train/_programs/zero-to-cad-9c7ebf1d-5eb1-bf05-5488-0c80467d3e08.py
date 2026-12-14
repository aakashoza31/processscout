import sand3d as s3d

KNOB_LENGTH = 80.0
KNOB_DIAMETER = 30.0
BODY_THICKNESS = 15.0
WALL_THICKNESS = 2.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 4.0
EDGE_CHAMFER = 0.3
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0

half_length = KNOB_LENGTH / 2
half_diameter = KNOB_DIAMETER / 2
profile_inner_x = half_length - WALL_THICKNESS
profile_inner_z = half_diameter - WALL_THICKNESS
half_body = BODY_THICKNESS / 2
profile = [
    (-profile_inner_x, -half_diameter),
    (profile_inner_x, -half_diameter),
    (profile_inner_x, -half_diameter + WALL_THICKNESS),
    (half_length, 0.0),
    (profile_inner_x, half_diameter - WALL_THICKNESS),
    (profile_inner_x, half_diameter),
    (-profile_inner_x, half_diameter),
    (-profile_inner_x, half_diameter - WALL_THICKNESS),
    (-half_length, 0.0),
    (-profile_inner_x, -half_diameter + WALL_THICKNESS),
]
body = s3d.extrude("knob_body", s3d.poly(profile), BODY_THICKNESS, on=s3d.Frame((0, -half_body, 0), normal=(0, 1, 0), up=(0, 0, 1)))
keyway_height = KNOB_DIAMETER - 2 * WALL_THICKNESS
s3d.pocket(body, s3d.rect(KEYWAY_WIDTH, keyway_height), depth=KEYWAY_DEPTH + WALL_THICKNESS, on=body.face("top").move(y=0))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.chamfer(body, EDGE_CHAMFER, angle=25)
