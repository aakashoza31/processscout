import sand3d as s3d

SMALL_WIDTH = 30.0
SMALL_HEIGHT = 20.0
LARGE_WIDTH = 80.0
LARGE_HEIGHT = 50.0
WALL_THICKNESS = 5.0
LOFT_LENGTH = 60.0
RIB_THICKNESS = 4.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 15.0
CHAMFER_DISTANCE = 1.0

outer = s3d.loft("outer shell",
    s3d.at(s3d.rect(SMALL_WIDTH, SMALL_HEIGHT), z=0),
    s3d.at(s3d.rect(LARGE_WIDTH, LARGE_HEIGHT), z=LOFT_LENGTH))
inner = s3d.loft("inner void",
    s3d.at(s3d.rect(SMALL_WIDTH - 2 * WALL_THICKNESS, SMALL_HEIGHT - 2 * WALL_THICKNESS), z=0),
    s3d.at(s3d.rect(LARGE_WIDTH - 2 * WALL_THICKNESS, LARGE_HEIGHT - 2 * WALL_THICKNESS), z=LOFT_LENGTH))
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DISTANCE)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, LARGE_WIDTH - 2 * MOUNT_HOLE_OFFSET, LARGE_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.extrude("internal rib", s3d.rect(RIB_THICKNESS, LARGE_HEIGHT - 2 * WALL_THICKNESS), LOFT_LENGTH), on=s3d.grid(5, 1, RIB_SPACING).move(x=-(LARGE_WIDTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2) + 24))
s3d.join(outer, ribs)