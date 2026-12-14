import sand3d as s3d

THICKNESS = 8.0
VERT_ARM_LENGTH = 70.0
HORIZ_ARM_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_CLEARANCE = 6.5
CHAMFER = 1.0

base = s3d.box("LBracketMount", HORIZ_ARM_LENGTH, VERT_ARM_LENGTH, THICKNESS)
pocket = s3d.extrude("pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH)
pocket = s3d.at(pocket, y=VERT_ARM_LENGTH / 2 - POCKET_WIDTH / 2)
s3d.cut(base, pocket)
s3d.chamfer(base, CHAMFER, edges="side")