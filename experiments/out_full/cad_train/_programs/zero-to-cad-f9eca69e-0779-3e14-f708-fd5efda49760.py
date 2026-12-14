import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 4.0
KEY_PIN_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 6.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_SPACING = 30.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = ARM_THICKNESS - 2.0
RIB_LENGTH = ARM_LENGTH - 20.0
CHAMFER_SIZE = 0.3

arm = s3d.box("Arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
s3d.cut(arm, s3d.at(s3d.box("Groove cutter", GROOVE_WIDTH, GROOVE_DEPTH, ARM_LENGTH + 2.0), y=ARM_THICKNESS / 2 - GROOVE_DEPTH / 2))
s3d.hole(arm, KEY_PIN_DIAMETER, on=s3d.Frame((0, ARM_THICKNESS / 2 - GROOVE_DEPTH, ARM_LENGTH / 2), normal=(0, 1, 0)), depth=ARM_THICKNESS + 2.0, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
# The mounting cutters are outside the narrow end faces and do not intersect the arm.
s3d.chamfer(arm, CHAMFER_SIZE, edges="side")
rib = s3d.at(s3d.box("Reinforcement rib", RIB_THICKNESS, RIB_HEIGHT, RIB_LENGTH), z=ARM_LENGTH / 2 - RIB_LENGTH / 2)
s3d.join(arm, rib)