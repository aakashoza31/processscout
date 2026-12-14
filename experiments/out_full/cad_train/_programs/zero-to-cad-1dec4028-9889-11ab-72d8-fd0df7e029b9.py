import sand3d as s3d

ARM_LENGTH = 80.0
ARM_DEPTH = 20.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 4.0
GUSSET_WIDTH = 30.0
GUSSET_THICKNESS = 6.0
GUSSET_HEIGHT = 25.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = 4
HOLE_OFFSET = 20.0
CHAMFER_DISTANCE = 0.8

arm_profile = s3d.poly([
    (-FLANGE_WIDTH / 2, ARM_DEPTH / 2),
    (FLANGE_WIDTH / 2, ARM_DEPTH / 2),
    (FLANGE_WIDTH / 2, ARM_DEPTH / 2 - FLANGE_THICKNESS),
    (WEB_THICKNESS / 2, ARM_DEPTH / 2 - FLANGE_THICKNESS),
    (WEB_THICKNESS / 2, -ARM_DEPTH / 2 + FLANGE_THICKNESS),
    (FLANGE_WIDTH / 2, -ARM_DEPTH / 2 + FLANGE_THICKNESS),
    (FLANGE_WIDTH / 2, -ARM_DEPTH / 2),
    (-FLANGE_WIDTH / 2, -ARM_DEPTH / 2),
    (-FLANGE_WIDTH / 2, -ARM_DEPTH / 2 + FLANGE_THICKNESS),
    (-WEB_THICKNESS / 2, -ARM_DEPTH / 2 + FLANGE_THICKNESS),
    (-WEB_THICKNESS / 2, ARM_DEPTH / 2 - FLANGE_THICKNESS),
    (-FLANGE_WIDTH / 2, ARM_DEPTH / 2 - FLANGE_THICKNESS),
], chamfer=CHAMFER_DISTANCE)
arm = s3d.extrude("Arm", arm_profile, ARM_LENGTH)

gusset = s3d.box("Gusset", GUSSET_WIDTH, GUSSET_THICKNESS, GUSSET_HEIGHT)
gusset = s3d.at(gusset, x=WEB_THICKNESS / 2 + GUSSET_THICKNESS / 2, z=(ARM_LENGTH - GUSSET_HEIGHT) / 2)
s3d.join(arm, gusset)

hole_depth = ARM_DEPTH - 2 * FLANGE_THICKNESS - 2.0
holes = s3d.ring(HOLE_COUNT, HOLE_SPACING)
# Frames are arranged on the vertical flange face, centred along the arm.
frames = [s3d.Frame((0, ARM_DEPTH / 2, HOLE_OFFSET + i * HOLE_SPACING), normal=(0, -1, 0), up=(0, 0, 1)) for i in range(HOLE_COUNT)]
s3d.hole(arm, HOLE_DIAMETER, on=frames, depth=hole_depth)
