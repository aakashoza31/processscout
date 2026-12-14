import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
THICKNESS = 8.0
FINGER_HEIGHT = 12.0
FINGER_WIDTH = 5.0
FINGER_THICKNESS = 2.0
FINGER_BASE = 4.0
MOUNT_HOLE_DIA = 4.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
CHAMFER = 1.0
FILLET_RADIUS = 2.0

step_radius = THICKNESS - FINGER_BASE
inner_step_radius = INNER_RADIUS + FINGER_WIDTH
arc_mid_radius = OUTER_RADIUS + 5
arc_mid_height = THICKNESS / 2
arc_center_radius = OUTER_RADIUS - 5 * (OUTER_RADIUS - arc_mid_radius) / (THICKNESS / 2)
arc_center_height = THICKNESS / 2
arc_radius = math.hypot(OUTER_RADIUS - arc_center_radius, THICKNESS / 2 - arc_center_height)
arc_start_angle = math.degrees(math.atan2(THICKNESS - arc_center_height, OUTER_RADIUS - arc_center_radius))
arc_end_angle = math.degrees(math.atan2(-arc_center_height, OUTER_RADIUS - arc_center_radius))
if arc_end_angle < arc_start_angle:
    arc_end_angle += 360
profile = s3d.poly([
    (INNER_RADIUS, 0),
    (INNER_RADIUS, step_radius),
    (inner_step_radius, step_radius),
    (inner_step_radius, THICKNESS),
    (OUTER_RADIUS, THICKNESS),
    s3d.arc(center=(arc_center_radius, arc_center_height), r=arc_radius, start=arc_start_angle, end=arc_end_angle),
    (OUTER_RADIUS, 0),
])
ring = s3d.revolve("Ring", profile)
s3d.fillet(ring, FILLET_RADIUS, edges="top")
slot = s3d.box("slot cutter", SLOT_LENGTH, THICKNESS + 2, SLOT_WIDTH)
slot = s3d.at(slot, y=OUTER_RADIUS - THICKNESS / 2, z=THICKNESS / 2)
s3d.cut(ring, slot)