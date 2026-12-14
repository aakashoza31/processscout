import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 40.0
BASE_THICKNESS = 5.0
CUT_WIDTH = 20.0
CUT_HEIGHT = 10.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0
RIB_SPACING = 12.0
RIB_COUNT = 4
RIB_Y_OFFSET = 4.0
CLEARANCE_DIAMETER = 8.0
CLEARANCE_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
CHAMFER_LEN = 0.8

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER_LEN), BASE_THICKNESS)
s3d.cut(base, s3d.at(s3d.extrude("central_cutout", s3d.rect(CUT_WIDTH, CUT_HEIGHT), BASE_THICKNESS), z=0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-MOUNT_HOLE_SPACING / 2, 0), (MOUNT_HOLE_SPACING / 2, 0)])

def rib(x, y):
    return s3d.extrude("rib", s3d.rect(RIB_THICKNESS, BASE_HEIGHT / 2, chamfer=CHAMFER_LEN), RIB_HEIGHT, on=s3d.Frame((x, y, 0)))

ribs = [rib(-BASE_WIDTH / 2 + RIB_SPACING / 2 + i * RIB_SPACING, RIB_Y_OFFSET if i % 2 == 0 else -RIB_Y_OFFSET) for i in range(RIB_COUNT)]
s3d.join(base, ribs)
s3d.hole(base, CLEARANCE_DIAMETER, depth=CLEARANCE_DEPTH, on=(0, 0, RIB_HEIGHT - CLEARANCE_DEPTH))