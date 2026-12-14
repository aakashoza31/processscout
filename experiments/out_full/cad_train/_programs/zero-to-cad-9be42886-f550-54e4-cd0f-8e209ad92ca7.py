import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 50
PLATE_THICKNESS = 8
SLOT_LENGTH = 20
SLOT_WIDTH = 8
SLOT_OFFSET = 15
D_CUTOUT_DIAMETER = 20
CHAMFER_SIZE = 0.2
HOLE_DIAMETER = 5
HOLE_OFFSET = 25
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_SPACING = 20
RIB_THICKNESS = 2
RIB_COUNT = int((PLATE_LENGTH - 2 * HOLE_OFFSET) / RIB_SPACING)

base = s3d.box("Base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
left_slot = s3d.at(s3d.extrude("Left slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3), x=-SLOT_OFFSET, z=-PLATE_THICKNESS)
right_slot = s3d.at(s3d.extrude("Right slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3), x=SLOT_OFFSET, z=-PLATE_THICKNESS)
s3d.cut(base, left_slot, right_slot)
round_cut = s3d.at(s3d.cylinder("Central round cutter", D_CUTOUT_DIAMETER, PLATE_THICKNESS * 3), z=-PLATE_THICKNESS)
s3d.cut(base, round_cut)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=-PLATE_LENGTH / 2 + HOLE_OFFSET + RIB_SPACING / 2, z=PLATE_THICKNESS)
s3d.join(base, rib)