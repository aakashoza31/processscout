import sand3d as s3d
OUTER_SIZE = 80.0
THICKNESS = 6.0
HOLE_DIAMETER = 20.0
CORNER_RADIUS = 5.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 10.0
CHAMFER_SIZE = 1.0
EMBOSS_DIAMETER = 30.0
EMBOSS_HEIGHT = 2.0
EMBOSS_OFFSET = 3.0

base = s3d.extrude("Part", s3d.rect(OUTER_SIZE, OUTER_SIZE, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=45)
s3d.hole(base, HOLE_DIAMETER)
slot_center_offset = OUTER_SIZE / 2 - SLOT_OFFSET - SLOT_LENGTH / 2
slots = s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), THICKNESS), on=s3d.grid(2, 2, 2 * slot_center_offset, 2 * slot_center_offset))
s3d.cut(base, slots)