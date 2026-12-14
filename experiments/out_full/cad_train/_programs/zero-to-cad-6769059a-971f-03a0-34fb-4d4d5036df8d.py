import sand3d as s3d

BLOCK_WIDTH = 40.0
BLOCK_DEPTH = 30.0
BLOCK_THICKNESS = 15.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 12.0
SLOT_DEPTH = 8.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DEPTH = 4.0
COUNTERSINK_ANGLE = 82.0
BOTTOM_FILLET = 2.0
RIB_WIDTH = 6.0
RIB_DEPTH = 4.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 5.0

part = s3d.box("Part", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_THICKNESS)
slot_frame = s3d.Frame((BLOCK_WIDTH / 2, 0, BLOCK_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(part, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=slot_frame)
s3d.hole(part, HOLE_DIAMETER, on=part.face("top"), csk=(COUNTERSINK_DEPTH, COUNTERSINK_ANGLE))
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_THICKNESS)
rib = s3d.at(rib, x=-BLOCK_WIDTH / 2 + RIB_OFFSET, z=RIB_THICKNESS / 2)
s3d.join(part, rib)
s3d.fillet(part, BOTTOM_FILLET, edges="side")