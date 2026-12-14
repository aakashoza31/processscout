import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 30.0
CENTRAL_BORE_DIAMETER = 12.0
INLET_WIDTH = 20.0
INLET_DEPTH = 10.0
INLET_CHAMFER = 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 8.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=INLET_CHAMFER), BLOCK_HEIGHT)
s3d.hole(base, CENTRAL_BORE_DIAMETER)
s3d.pocket(base, s3d.rect(INLET_WIDTH, INLET_WIDTH, chamfer=INLET_CHAMFER), depth=INLET_DEPTH, on=base.face("top"))
rib_length = BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET
x_offset = BLOCK_LENGTH / 2 - MOUNT_HOLE_OFFSET
rib_y_offset = BLOCK_WIDTH / 2 - MOUNT_HOLE_OFFSET
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, rib_length), RIB_HEIGHT)
s3d.join(base, s3d.at(rib, x=x_offset, z=BLOCK_HEIGHT), s3d.at(s3d.copy(rib), x=-x_offset, z=BLOCK_HEIGHT), s3d.at(s3d.copy(rib), x=0, y=rib_y_offset, z=BLOCK_HEIGHT, rz=90), s3d.at(s3d.copy(rib), x=0, y=-rib_y_offset, z=BLOCK_HEIGHT, rz=90))
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=BLOCK_HEIGHT + 0.01, on=[s3d.Frame((BLOCK_LENGTH / 2, -BLOCK_WIDTH / 4, BLOCK_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((BLOCK_LENGTH / 2, BLOCK_WIDTH / 4, BLOCK_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-BLOCK_LENGTH / 2, -BLOCK_WIDTH / 4, BLOCK_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-BLOCK_LENGTH / 2, BLOCK_WIDTH / 4, BLOCK_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1))])