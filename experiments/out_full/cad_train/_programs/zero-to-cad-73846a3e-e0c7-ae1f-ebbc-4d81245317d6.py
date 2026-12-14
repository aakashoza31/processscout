import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_X = 10.0
HOLE_OFFSET_Y = -5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_OFFSET = 12.0
CHAMFER_DIST = 0.8
FILLET_RADIUS = 1.2
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0

base = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(PLATE_LENGTH - 2 * RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.fillet(rib, FILLET_RADIUS, edges="top")
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((HOLE_OFFSET_X, HOLE_OFFSET_Y, 0))])
mount_x = PLATE_LENGTH / 2 - MOUNT_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_OFFSET
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))