import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 5.0
POCKET_LENGTH = 20.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_CLEARANCE = 0.5
HOLE_SPACING = 20.0
HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("Parametric arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, ARM_LENGTH, RIB_HEIGHT), z=ARM_THICKNESS - CHAMFER_DISTANCE)
s3d.join(base, rib)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_LENGTH), y=ARM_WIDTH / 2 - POCKET_DEPTH / 2, z=ARM_THICKNESS / 2 - POCKET_DEPTH / 2)
s3d.cut(base, pocket)
hole_frames = [s3d.Frame((-30, 0, 1), normal=(0, 1, 0)), s3d.Frame((-10, 0, 1), normal=(0, 1, 0)), s3d.Frame((-30, 0, 21), normal=(0, 1, 0)), s3d.Frame((-10, 0, 21), normal=(0, 1, 0))]
s3d.hole(base, HOLE_DIAMETER + HOLE_CLEARANCE, depth=ARM_WIDTH + POCKET_DEPTH, on=hole_frames)