import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 40
BLOCK_HEIGHT = 12
POCKET_LENGTH = 50
POCKET_WIDTH = 25
POCKET_DEPTH = 6
RIB_WIDTH = 10
RIB_HEIGHT = 6
HOLE_DIAMETER = 3
HOLE_SPACING = 12
HOLE_DEPTH = BLOCK_HEIGHT - 2
CHAMFER_DISTANCE = 0.5

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.cut(part, s3d.extrude("Slot cutter", s3d.slot(BLOCK_LENGTH * 0.6, BLOCK_WIDTH * 0.2), BLOCK_HEIGHT + RIB_HEIGHT, both=True))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")
pocket = s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH + 0.01), x=-10, z=BLOCK_HEIGHT - POCKET_DEPTH - 0.01)
s3d.cut(part, pocket)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, BLOCK_WIDTH, RIB_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(part, rib)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top"))