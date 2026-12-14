import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 20.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 70.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
MARGIN = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0
BLOCK_FILLET_RADIUS = 2.0
base = s3d.at(s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, r=BLOCK_FILLET_RADIUS), HEIGHT), z=0.5)
slot = s3d.at(s3d.extrude("Slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), HEIGHT / 2), z=0.5)
s3d.cut(base, slot)
rib_offset_y = WIDTH / 2 - MARGIN - RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", LENGTH - 2 * MARGIN, RIB_WIDTH, RIB_HEIGHT + 0.5), y=rib_offset_y, z=0)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HEIGHT + RIB_HEIGHT + 1, on=[s3d.Frame((-LENGTH / 2 + HOLE_OFFSET, 0, HEIGHT + 0.5)), s3d.Frame((LENGTH / 2 - HOLE_OFFSET, 0, HEIGHT + 0.5))])