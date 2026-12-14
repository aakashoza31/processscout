import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
RIM_FILLET = 3.0
CENTRAL_HOLE_DIAMETER = 20.0
VOID_THICKNESS = 3.0
RIB_MARGIN = 5.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 12.0

base = s3d.extrude("JointBlock", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=RIM_FILLET), BLOCK_HEIGHT)
void_height = BLOCK_HEIGHT - 2 * RIM_FILLET
x_voids = s3d.extrude("XVoid", s3d.rect(VOID_THICKNESS, BLOCK_WIDTH - 2 * RIB_MARGIN), void_height)
x_voids = s3d.at(x_voids, on=s3d.grid(6, 1, RIB_SPACING).move(x=-5), z=-void_height / 2)
s3d.cut(base, x_voids)

y_voids = s3d.extrude("YVoid", s3d.rect(BLOCK_LENGTH - 2 * RIB_MARGIN, VOID_THICKNESS), void_height)
y_voids = s3d.at(y_voids, on=s3d.grid(5, 1, RIB_SPACING).move(y=-1), z=-void_height / 2)
s3d.cut(base, y_voids)

s3d.hole(base, CENTRAL_HOLE_DIAMETER)
mounts_x = s3d.grid(1, 3, 0, (BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET) / 2).move(x=BLOCK_LENGTH / 2)
mounts_y = s3d.grid(3, 1, (BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET) / 2).move(y=BLOCK_WIDTH / 2)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mounts_x)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mounts_x.move(x=-BLOCK_LENGTH))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mounts_y)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mounts_y.move(y=-BLOCK_WIDTH))