import sand3d as s3d

KNOB_MAX_RADIUS = 25.0
KNOB_BODY_HEIGHT = 40.0
SHOULDER_RADIUS = 18.0
SHOULDER_HEIGHT = 5.0
SHAFT_RADIUS = 7.0
SHAFT_HEIGHT = 10.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 3.0
BASE_FILLET_RADIUS = 2.0
MOUNT_HOLE_RADIUS = 2.5
MOUNT_HOLE_OFFSET = 12.0

groove_inner_radius = KNOB_MAX_RADIUS - GROOVE_DEPTH
groove_outer_radius = groove_inner_radius - GROOVE_WIDTH
shoulder_start_height = KNOB_BODY_HEIGHT - SHOULDER_HEIGHT
knob = s3d.revolve("Knob", [(0, 0), (groove_outer_radius, 0), (groove_outer_radius, 2.0), (groove_inner_radius, 2.0), (groove_inner_radius, 0), (KNOB_MAX_RADIUS, 0), (KNOB_MAX_RADIUS, shoulder_start_height), (SHOULDER_RADIUS, shoulder_start_height), (0, KNOB_BODY_HEIGHT)])
s3d.hole(knob, 2 * MOUNT_HOLE_RADIUS, on=(MOUNT_HOLE_OFFSET, 0))