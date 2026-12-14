import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
BASE_RADIUS = 8.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0
KEYWAY_LENGTH = 60.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.8
RIB_SPACING = 15.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 5.0
CLEARANCE = 2.0

base = s3d.extrude("Base", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=FILLET_RADIUS), ARM_THICKNESS)
keyway = s3d.at(s3d.extrude("Keyway", s3d.rect(KEYWAY_LENGTH, KEYWAY_WIDTH), KEYWAY_DEPTH + ARM_THICKNESS), x=0, y=0, z=ARM_THICKNESS - KEYWAY_DEPTH)
s3d.cut(base, keyway)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, ARM_WIDTH - 2 * CLEARANCE), RIB_HEIGHT), x=0, y=0, z=ARM_THICKNESS)
s3d.join(base, s3d.at(ribs, x=-24.5), s3d.at(s3d.copy(ribs), x=-9.5), s3d.at(s3d.copy(ribs), x=5.5), s3d.at(s3d.copy(ribs), x=20.5))
s3d.hole(base, MOUNT_HOLE_DIA, on=(ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0))
s3d.chamfer(base, CHAMFER_DIST, edges="side", angle=25)