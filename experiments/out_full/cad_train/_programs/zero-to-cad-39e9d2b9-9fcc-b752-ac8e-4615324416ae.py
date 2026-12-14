import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SPLIT_GAP = 2.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 5.0
EDGE_CHAMFER = 1.0

arm = s3d.box("ParametricArm", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS)
split = s3d.at(s3d.box("SplitCut", SPLIT_GAP, ARM_LENGTH, ARM_THICKNESS / 2), z=ARM_THICKNESS / 2)
s3d.cut(arm, split)
s3d.chamfer(arm, EDGE_CHAMFER, edges="side")