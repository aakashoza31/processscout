import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
CUTOUT_WIDTH = 20.0
CUTOUT_HEIGHT = 5.0
CUTOUT_OFFSET = 20.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
CHAMFER_LEN = 1.0

arm = s3d.box("Arm", ARM_LENGTH, ARM_THICKNESS, ARM_WIDTH)
s3d.chamfer(arm, CHAMFER_LEN, edges="side")
s3d.chamfer(arm, CHAMFER_LEN, edges="top")
cutout_center_x = -ARM_LENGTH / 2 + CUTOUT_OFFSET + CUTOUT_WIDTH / 2
cutout_depth = ARM_WIDTH / 2
pocket_profile = s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT)
pocket_tool = s3d.at(s3d.extrude("cutout", pocket_profile, cutout_depth), x=cutout_center_x, y=0, z=ARM_WIDTH-cutout_depth)
s3d.cut(arm, pocket_tool)