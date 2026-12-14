import sand3d as s3d

OUTER_DIA = 80.0
THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.5
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DIA = 12.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 30.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
POCKET_DIA = 15.0
POCKET_DEPTH = 2.0
RIB_HOLE_DIA = 2.0

base = s3d.cylinder("Part", OUTER_DIA, THICKNESS)
rib = s3d.tube("Peripheral rib", OUTER_DIA + 2 * RIB_WIDTH, OUTER_DIA, RIB_HEIGHT)
rib = s3d.at(rib, z=0)
base = s3d.join(base, rib)
s3d.hole(base, COUNTERSINK_DIA, depth=THICKNESS)
s3d.pocket(base, s3d.circle(POCKET_DIA), depth=POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
s3d.hole(base, RIB_HOLE_DIA, on=s3d.ring(6, OUTER_DIA / 2 + RIB_WIDTH / 2))