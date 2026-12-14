import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 15.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 20.0
HOLE_RADIUS = 4.0
CBORE_OUTER_RADIUS = 8.0
CBORE_DEPTH = 5.0
CHAMFER_SIZE = 1.5
RIB_THICKNESS = 5.0
RIB_OFFSET = 10.0
RIB_LENGTH_ALONG_FACE = 30.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
CUTOUT_DIAMETER = 12.0

block = s3d.at(s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS), z=BOSS_HEIGHT)
s3d.chamfer(block, CHAMFER_SIZE, angle=45)
s3d.join(block, s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT))
rib = s3d.at(s3d.box("Rib", RIB_LENGTH_ALONG_FACE, RIB_OFFSET, RIB_THICKNESS), y=BLOCK_WIDTH / 2 + RIB_OFFSET / 2, z=BOSS_HEIGHT + (BLOCK_THICKNESS - RIB_THICKNESS) / 2)
s3d.join(block, rib)
s3d.pocket(block, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=2.0, on=block.face("top").move(x=-SLOT_LENGTH / 2))
s3d.pocket(block, s3d.circle(CUTOUT_DIAMETER), depth=2.0, on=block.face("top"))
s3d.hole(block, HOLE_RADIUS * 2, cbore=(CBORE_OUTER_RADIUS * 2, CBORE_DEPTH))
