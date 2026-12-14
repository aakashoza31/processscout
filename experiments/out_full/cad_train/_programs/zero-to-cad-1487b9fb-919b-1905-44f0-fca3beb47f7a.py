import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
PIVOT_RADIUS = 6.0
SHOULDER_WIDTH = 30.0
SHOULDER_HEIGHT = 12.0
SHOULDER_DEPTH = 4.0
SHOULDER_CLEARANCE_RADIUS = 4.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
NUM_HOLES_X = 4
NUM_HOLES_Y = 2
CHAMFER_SIZE = 1.0

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(arm, PIVOT_RADIUS * 2)
shoulder_x = -ARM_LENGTH / 4
pocket = s3d.at(s3d.extrude("Shoulder pocket", s3d.rect(SHOULDER_WIDTH, SHOULDER_HEIGHT), SHOULDER_DEPTH + 1), x=shoulder_x, z=ARM_THICKNESS - SHOULDER_DEPTH)
s3d.cut(arm, pocket)
island = s3d.at(s3d.cylinder("Shoulder island", SHOULDER_CLEARANCE_RADIUS * 2, SHOULDER_DEPTH), x=shoulder_x, z=ARM_THICKNESS - SHOULDER_DEPTH)
s3d.join(arm, island)
holes = s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=ARM_LENGTH / 4)
s3d.hole(arm, HOLE_DIAMETER, depth=HOLE_DEPTH, on=holes)
s3d.chamfer(arm, CHAMFER_SIZE, edges="side")