import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
LENGTH = 30.0
WALL_THICKNESS = 5.0
SPLIT_GAP = 2.0
SET_SCREW_SLOT_WIDTH = 4.0
SET_SCREW_SLOT_LENGTH = 12.0
SET_SCREW_SLOT_DEPTH = 6.0
FILLET_RADIUS = 2.0
SLOT_ANGLE = 45.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.revolve("Part", [(outer_radius, 0), (outer_radius, LENGTH - FILLET_RADIUS), (outer_radius - FILLET_RADIUS + FILLET_RADIUS * math.cos(math.pi / 4), LENGTH - FILLET_RADIUS + FILLET_RADIUS * math.sin(math.pi / 4)), (outer_radius - FILLET_RADIUS + FILLET_RADIUS * math.cos(math.pi / 2), LENGTH - FILLET_RADIUS + FILLET_RADIUS * math.sin(math.pi / 2)), (0, LENGTH), (0, 0)])
cavity = s3d.at(s3d.cylinder("Inner cavity", inner_radius * 2, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.delete(cavity)
split = s3d.at(s3d.box("Split", SPLIT_GAP, WALL_THICKNESS + 1, LENGTH + 2), x=outer_radius - SPLIT_GAP / 2, z=-(LENGTH + 2) / 2)
s3d.cut(body, split)
s3d.delete(split)
slot = s3d.at(s3d.box("Slot", SET_SCREW_SLOT_DEPTH, SET_SCREW_SLOT_WIDTH, SET_SCREW_SLOT_LENGTH), x=outer_radius - SET_SCREW_SLOT_DEPTH / 2, z=-SET_SCREW_SLOT_LENGTH / 2)
slots = [s3d.at(s3d.copy(slot), rz=a) for a in (0.0, -SLOT_ANGLE, SLOT_ANGLE)]
s3d.cut(body, slots)
s3d.delete(slot)
for cutter in slots:
    s3d.delete(cutter)