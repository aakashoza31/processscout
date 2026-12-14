import sand3d as s3d

OUTER_DIAMETER = 80.0
NECK_DIAMETER = 20.0
THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 5.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 2.0
SLOT_LENGTH = (OUTER_DIAMETER - NECK_DIAMETER) / 2.0 - 5.0

part = s3d.extrude("Part", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(part, NECK_DIAMETER)
rib_offset = NECK_DIAMETER / 2.0 + RIB_THICKNESS / 2.0
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS), on=s3d.grid(2, 1, 2 * rib_offset))
s3d.join(part, ribs)
slot_x_position = NECK_DIAMETER / 2.0 + SLOT_LENGTH / 2.0
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, THICKNESS), x=slot_x_position, z=-0.05)
s3d.cut(part, slot)