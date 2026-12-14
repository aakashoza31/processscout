import sand3d as s3d
import math

FRONT_X = 0.0
NOSE_RADIUS = 0.15
SHOULDER_X = 1.35
BODY_LENGTH = 14.0
BODY_RADIUS = 1.5
CHAMFER_WIDTH = 0.5
SLOT_WIDTH = 3.0
SLOT_HEIGHT = 0.4
SLOT_DEPTH = 0.8

chamfer_start_x = SHOULDER_X - CHAMFER_WIDTH * (SHOULDER_X / math.sqrt(SHOULDER_X * SHOULDER_X + (BODY_RADIUS - NOSE_RADIUS) ** 2))
chamfer_start_radius = NOSE_RADIUS + (BODY_RADIUS - NOSE_RADIUS) * (chamfer_start_x / SHOULDER_X)
chamfer_end_x = SHOULDER_X + CHAMFER_WIDTH
profile = [(0.0, FRONT_X), (NOSE_RADIUS, FRONT_X), (chamfer_start_radius, chamfer_start_x), (BODY_RADIUS, chamfer_end_x), (BODY_RADIUS, BODY_LENGTH), (0.0, BODY_LENGTH)]
part = s3d.revolve("part", profile)
part = s3d.transform(part, x=-BODY_LENGTH / 2, z=BODY_RADIUS, ry=90)
slot = s3d.box("end_slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=FRONT_X - BODY_LENGTH / 2 + SLOT_DEPTH / 2, z=BODY_RADIUS)
s3d.cut(part, slot)