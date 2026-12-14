import sand3d as s3d

OUTER_DIAMETER = 70
WALL_THICKNESS = 2.0
SHELL_HEIGHT = 30
BOSS_DIAMETER = 30
BOSS_HEIGHT = 20
SLOT_WIDTH = 5
SLOT_LENGTH = 40
CHAMFER_DISTANCE = 1.0
CLEARANCE = 1.0

shell = s3d.cylinder("Shell", OUTER_DIAMETER, SHELL_HEIGHT)
slot_cutter = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SHELL_HEIGHT, SLOT_LENGTH), x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, y=-SHELL_HEIGHT / 2, z=-SLOT_LENGTH / 2)
s3d.cut(shell, slot_cutter)
s3d.chamfer(shell, CHAMFER_DISTANCE, edges="top", angle=30)