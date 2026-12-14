import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
SPINDLE_LENGTH = 100.0
BORE_DIAMETER_SMALL = 20.0
BORE_DIAMETER_LARGE = 40.0
TEE_BRANCH_DIAMETER = 30.0
TEE_BRANCH_LENGTH = 40.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

spindle = s3d.cylinder("Spindle", OUTER_DIAMETER, SPINDLE_LENGTH)
spindle = s3d.at(spindle, x=-12.5, z=TEE_BRANCH_LENGTH)
cavity = s3d.cylinder("Shell cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, SPINDLE_LENGTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=-12.5, z=TEE_BRANCH_LENGTH + WALL_THICKNESS)
s3d.cut(spindle, cavity)
bore = s3d.cone("Tapered bore cutter", BORE_DIAMETER_LARGE, SPINDLE_LENGTH + 2 * WALL_THICKNESS, d2=BORE_DIAMETER_SMALL)
bore = s3d.at(bore, x=-12.5, z=TEE_BRANCH_LENGTH - WALL_THICKNESS)
s3d.cut(spindle, bore)
branch = s3d.cylinder("Tee branch", TEE_BRANCH_DIAMETER, TEE_BRANCH_LENGTH)
branch = s3d.at(branch, x=37.5, z=0)
s3d.join(spindle, branch)
s3d.fillet(spindle, FILLET_RADIUS, edges="top bottom")