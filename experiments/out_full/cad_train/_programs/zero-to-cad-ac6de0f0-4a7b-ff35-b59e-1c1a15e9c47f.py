import sand3d as s3d
OUTER_DIA = 80.0
LENGTH = 60.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 6
LIP_HEIGHT = 8.0
LIP_DIA = 30.0
CHAMFER = 1.0

body = s3d.tube("body", OUTER_DIA, OUTER_DIA - 2 * WALL_THICKNESS, LENGTH)
lip = s3d.at(s3d.cylinder("lip", LIP_DIA, LIP_HEIGHT), z=LENGTH)
s3d.join(body, lip)
s3d.chamfer(body, CHAMFER, angle=1.0)
slot_depth = WALL_THICKNESS + 0.2
slot = s3d.at(s3d.box("slot", slot_depth, SLOT_WIDTH, LENGTH), z=-LENGTH / 2)
s3d.cut(body, s3d.at(slot, on=s3d.ring(SLOT_COUNT, OUTER_DIA / 2 - WALL_THICKNESS / 2)))