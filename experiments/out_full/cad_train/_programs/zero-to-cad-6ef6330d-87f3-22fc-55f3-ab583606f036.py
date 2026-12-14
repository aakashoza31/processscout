import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 6.0
CHAMFER_SIZE = 1.0

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
pocket_tool = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT), y=ARM_WIDTH / 2 - POCKET_DEPTH / 2, z=ARM_THICKNESS / 2 - POCKET_HEIGHT / 2)
s3d.cut(arm, pocket_tool)
s3d.chamfer(arm, CHAMFER_SIZE, edges="bottom")