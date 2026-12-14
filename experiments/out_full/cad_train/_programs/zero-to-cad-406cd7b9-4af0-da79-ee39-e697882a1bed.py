import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 20.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 50.0
CHAMFER_SIZE = 1.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
POCKET_OFFSET = 15.0

base = s3d.extrude("Parametric_Solid", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("Rear_Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_SIZE), RIB_HEIGHT), y=-BASE_WIDTH / 2 + 1.5)
s3d.join(base, rib)
pockets = s3d.at(s3d.extrude("Pocket_Cutter", s3d.rect(POCKET_WIDTH, POCKET_DEPTH, chamfer=CHAMFER_SIZE), POCKET_DEPTH + BASE_THICKNESS), on=s3d.grid(2, 1, 2 * POCKET_OFFSET), z=BASE_THICKNESS - POCKET_DEPTH)
s3d.cut(base, pockets)
hole_frames = s3d.grid(2, 1, HOLE_SPACING, on=s3d.Frame((0, 0, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(base, HOLE_DIAMETER, on=hole_frames, depth=BASE_WIDTH + 2 * BASE_THICKNESS)
