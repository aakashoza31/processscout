import sand3d as s3d

LID_DIAMETER = 80.0
LID_RADIUS = LID_DIAMETER / 2
LID_HEIGHT = 15.0
VENT_DIAMETER = 10.0
LATCH_WIDTH = 12.0
LATCH_THICKNESS = 3.0
LATCH_HEIGHT = 6.0
SHELL_THICKNESS = 1.5
CHAMFER_SIZE = 0.5

lid = s3d.cylinder("Lid", LID_DIAMETER, LID_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", LID_DIAMETER - 2 * SHELL_THICKNESS, LID_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(lid, cavity)
s3d.hole(lid, VENT_DIAMETER)
latch_offset_x = LID_RADIUS - SHELL_THICKNESS / 2
latch = s3d.at(s3d.box("Latch", LATCH_THICKNESS, LATCH_WIDTH, LATCH_HEIGHT), x=latch_offset_x, z=LID_HEIGHT - LATCH_HEIGHT)
s3d.join(lid, latch)
s3d.chamfer(lid, CHAMFER_SIZE, edges="top")