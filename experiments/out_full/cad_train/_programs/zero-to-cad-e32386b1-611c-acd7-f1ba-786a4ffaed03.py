import sand3d as s3d

LENGTH = 80
WIDTH = 40
THICKNESS = 12
RIB_THICK = 8
RIB_WIDTH = 24
HOLE_DIA = 12
SLOT_OFFSET = 15
SLOT_WIDTH = 14
SLOT_DEPTH = THICKNESS

base = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_DEPTH, SLOT_WIDTH), THICKNESS), x=-LENGTH / 2 + SLOT_OFFSET)
s3d.cut(base, slot)
rib = s3d.at(s3d.box("Rib", RIB_THICK, RIB_WIDTH, THICKNESS), z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA)