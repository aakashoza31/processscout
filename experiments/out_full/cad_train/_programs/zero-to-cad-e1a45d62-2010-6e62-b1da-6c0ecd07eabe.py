import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
LIP_MARGIN = 6.0
LIP_STEP_DEPTH = 10.0
LIP_STEP_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 12.0
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 10.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
LIP_LENGTH = BRACKET_LENGTH - 2 * LIP_MARGIN
HOLE_SPACING = (BRACKET_LENGTH - 2 * MOUNT_HOLE_OFFSET) / 3
base = s3d.box("BasePlate", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
lip = s3d.at(s3d.box("SteppedLip", LIP_LENGTH, LIP_STEP_DEPTH, LIP_STEP_HEIGHT), z=BRACKET_THICKNESS)
s3d.chamfer(lip, CHAMFER_SIZE, edges="all", angle=45)
s3d.join(base, lip)
mount_frames = [s3d.Frame((-28, 0, 0), normal=(0, 1, 0)), s3d.Frame((-28 + HOLE_SPACING, 0, 0), normal=(0, 1, 0)), s3d.Frame((-28 + 2 * HOLE_SPACING, 0, 0), normal=(0, 1, 0)), s3d.Frame((28, 0, 0), normal=(0, 1, 0))]
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mount_frames, depth=BRACKET_WIDTH)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, BRACKET_THICKNESS + LIP_STEP_HEIGHT), normal=(0, 0, -1)))