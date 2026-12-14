import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
CHAMFER_SIZE = 0.5
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 4.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, x=BLOCK_LENGTH / 2 + RIB_THICKNESS / 2, z=BLOCK_HEIGHT / 2 - RIB_THICKNESS / 2)
other_rib = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(block, rib, other_rib)
s3d.chamfer(block, CHAMFER_SIZE)
s3d.pocket(block, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=block.face("top"))
s3d.hole(block, HOLE_DIAMETER, depth=BLOCK_HEIGHT, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.hole(block, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.grid(2, 1, HOLE_SPACING))