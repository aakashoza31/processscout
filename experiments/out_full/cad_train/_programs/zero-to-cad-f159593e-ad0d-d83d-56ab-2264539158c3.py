import sand3d as s3d

CLAMP_LENGTH = 80
CLAMP_WIDTH = 30
CLAMP_THICKNESS = 12
SLOT_WIDTH = 8
SLOT_LENGTH = 40
SLOT_OFFSET = 5
HOLE_DIAMETER = 6
CHAMFER_DISTANCE = 2
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_SPACING = 20
NOTCH_RADIUS = 5

plate = s3d.extrude("Clamp", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH), CLAMP_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
slot_center_x = -CLAMP_LENGTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), CLAMP_THICKNESS + 2 * (CHAMFER_DISTANCE + 1)), x=slot_center_x, z=-(CHAMFER_DISTANCE + 1))
s3d.cut(plate, slot)
s3d.hole(plate, NOTCH_RADIUS * 2, on=(0, 0))