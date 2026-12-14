import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
HEIGHT = 30.0
WALL = 15.0
CHAMFER = 5.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 6.0
SLOT_OFFSET = 8.0
SCREW_DIA = 8.0
CSK_DIA = 12.0
CSK_DEPTH = 4.0
SCREW_X = 30.0
SCREW_Y = 20.0
SCREW_Z = 25.0

block = s3d.extrude("outer_block", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(block, CHAMFER, edges="top", angle=45)
s3d.pocket(block, s3d.rect(WIDTH - 2 * WALL, DEPTH - 2 * WALL), depth=HEIGHT)
s3d.hole(block, SCREW_DIA, on=(SCREW_X, SCREW_Y), depth=HEIGHT, cbore=(CSK_DIA, CSK_DEPTH))