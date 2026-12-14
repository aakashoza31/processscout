import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 12.0
WALL_THICKNESS = 4.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 8.0
RELIEF_CUT_WIDTH = 20.0
RELIEF_CUT_DEPTH = 6.0
RELIEF_CUT_OFFSET = 15.0
CHAMFER_RADIUS = 1.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

plate = s3d.extrude("result", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=CHAMFER_RADIUS), BLOCK_HEIGHT)
s3d.hole(plate, BEARING_DIAMETER, depth=BEARING_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
relief_height = BLOCK_HEIGHT - 2 * WALL_THICKNESS
relief_profile = s3d.rect(RELIEF_CUT_WIDTH, RELIEF_CUT_DEPTH + WALL_THICKNESS)
relief_a = s3d.at(s3d.extrude("relief_a", relief_profile, relief_height), x=-BLOCK_LENGTH / 2 + RELIEF_CUT_OFFSET + RELIEF_CUT_WIDTH / 2, y=-BLOCK_WIDTH / 2 + RELIEF_CUT_DEPTH / 2, z=WALL_THICKNESS)
relief_b = s3d.at(s3d.extrude("relief_b", relief_profile, relief_height), x=BLOCK_LENGTH / 2 - RELIEF_CUT_OFFSET - RELIEF_CUT_WIDTH / 2, y=BLOCK_WIDTH / 2 - RELIEF_CUT_DEPTH / 2, z=WALL_THICKNESS)
s3d.cut(plate, relief_a, relief_b)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, x=-BLOCK_LENGTH / 2 + RIB_SPACING, z=BLOCK_HEIGHT)
rib2 = s3d.at(s3d.copy(rib), x=BLOCK_LENGTH / 2 - RIB_SPACING, z=BLOCK_HEIGHT)
s3d.join(plate, ribs, rib2)