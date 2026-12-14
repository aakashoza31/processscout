import sand3d as s3d
HEAD_DIAMETER = 30.0
HEAD_HEIGHT = 5.0
SHANK_LENGTH = 45.0
SHANK_DIAMETER = 6.0
THROUGH_HOLE_DIAMETER = 3.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 2.0
CHAMFER = 0.5
TOTAL_HEIGHT = SHANK_LENGTH + HEAD_HEIGHT
shank = s3d.cylinder("Shank", SHANK_DIAMETER, SHANK_LENGTH)
head = s3d.at(s3d.cylinder("Head", HEAD_DIAMETER, HEAD_HEIGHT), z=SHANK_LENGTH)
s3d.join(shank, head)
s3d.hole(shank, THROUGH_HOLE_DIAMETER, depth=TOTAL_HEIGHT)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH), z=TOTAL_HEIGHT - SLOT_DEPTH)
s3d.cut(shank, slot)
s3d.chamfer(shank, CHAMFER, edges="top")