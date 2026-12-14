import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 40.0
OUTER_LENGTH = 80.0
CORNER_RADIUS = 5.0
WALL_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
INSERT_DIAMETER = 8.0
INSERT_LENGTH = 20.0

block = s3d.extrude("Block", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), OUTER_LENGTH)
s3d.chamfer(block, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.pocket(block, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), depth=OUTER_LENGTH - WALL_THICKNESS, on=block.face("top"))
s3d.hole(block, INSERT_DIAMETER, depth=INSERT_LENGTH, on=s3d.Frame((OUTER_WIDTH / 2, 0, OUTER_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))