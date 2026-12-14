import sand3d as s3d
OUTER_DIAMETER = 100
THICKNESS = 20
CENTRAL_HOLE_DIAMETER = 10
ARM_LENGTH = 40
ARM_WIDTH = 20
SLOT_LENGTH = 12
SLOT_WIDTH = 8
SLOT_DEPTH = THICKNESS - 2
CHAMFER_DIST = 0.5

body = s3d.extrude("cross_body", s3d.rect(ARM_WIDTH, ARM_LENGTH * 2), THICKNESS)
horizontal = s3d.extrude("horizontal_arm", s3d.rect(ARM_LENGTH * 2, ARM_WIDTH), THICKNESS)
s3d.join(body, horizontal)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
slots = s3d.box("slot_tool", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH)
s3d.cut(body, s3d.at(slots, on=s3d.grid(2, 1, 2 * (ARM_LENGTH - SLOT_LENGTH / 2))))
vertical_slots = s3d.box("vertical_slot_tool", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH)
s3d.cut(body, s3d.at(vertical_slots, on=s3d.grid(1, 2, 0, 2 * (ARM_LENGTH - SLOT_LENGTH / 2))))
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=45)