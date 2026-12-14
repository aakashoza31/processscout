import sand3d as s3d

BLOCK_WIDTH = 60
BLOCK_LENGTH = 40
BLOCK_THICKNESS = 20
HOLE_DIAMETER = 12
RIB_THICKNESS = 5
RIB_HEIGHT = 6
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_SPACING = 20
POCKET_DEPTH = 8
CHAMFER_DISTANCE = 1

base = s3d.box("Base", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_THICKNESS)
s3d.hole(base, HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER_DISTANCE)
rib = s3d.extrude("Rib", s3d.rect(BLOCK_WIDTH, BLOCK_LENGTH), RIB_HEIGHT, on=base.face("top"))
s3d.pocket(rib, s3d.rect(BLOCK_WIDTH - 2 * RIB_THICKNESS, BLOCK_LENGTH - 2 * RIB_THICKNESS), depth=RIB_HEIGHT, on=rib.face("top"))
s3d.join(base, rib)
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=BLOCK_WIDTH, on=[s3d.Frame((0, MOUNT_HOLE_SPACING / 2, BLOCK_THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, BLOCK_THICKNESS / 2), normal=(1, 0, 0))])
s3d.pocket(base, s3d.rect(BLOCK_WIDTH - 2 * RIB_THICKNESS, BLOCK_LENGTH - 2 * RIB_THICKNESS), depth=POCKET_DEPTH, on=base.face("bottom"))