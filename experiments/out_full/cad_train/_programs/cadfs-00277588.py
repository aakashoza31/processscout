import sand3d as s3d
import math

BODY_RADIUS = 100.0
FORWARD_DEPTH = 100.0
REVERSE_DEPTH = 25.4
DRAFT_ANGLE = 3.0
SEGMENT_COUNT = 128
POCKET_DEPTH = 10.0
CUTTER_MARGIN = 1.0

reverse_radius = BODY_RADIUS - REVERSE_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
forward_radius = BODY_RADIUS - FORWARD_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
body_length = FORWARD_DEPTH + REVERSE_DEPTH
body = s3d.cone("Drafted body", reverse_radius * 2, body_length, d2=forward_radius * 2)
pocket_profile = s3d.poly([
    (-73.46, -8.46),
    (-44.06, 59.39),
    (29.40, 67.85),
    (73.46, 8.46),
    (44.06, -59.39),
    (-29.40, -67.85),
])
pocket_bottom_z = (FORWARD_DEPTH - REVERSE_DEPTH) / 2 - REVERSE_DEPTH - POCKET_DEPTH
cutter = s3d.at(s3d.extrude("Hexagonal pocket cutter", pocket_profile, POCKET_DEPTH + CUTTER_MARGIN), z=pocket_bottom_z)
s3d.cut(body, cutter)