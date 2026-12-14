import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 5.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 10.0
RIB_HEIGHT = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.5

block = s3d.box("block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
cavity = s3d.box("cavity", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(block, cavity)
s3d.hole(block, BEARING_DIAMETER, on=block.face("top"), depth=BEARING_DEPTH)
rim = s3d.extrude("rib", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), RIB_HEIGHT)
s3d.at(rim, z=BLOCK_HEIGHT)
rim_cutter = s3d.box("rib cutter", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT + WALL_THICKNESS)
s3d.at(rim_cutter, z=BLOCK_HEIGHT - WALL_THICKNESS / 2)
s3d.cut(rim, rim_cutter)
s3d.join(block, rim)
s3d.fillet(block, FILLET_RADIUS, edges="top")
s3d.chamfer(block, CHAMFER_DIST, edges="bottom")