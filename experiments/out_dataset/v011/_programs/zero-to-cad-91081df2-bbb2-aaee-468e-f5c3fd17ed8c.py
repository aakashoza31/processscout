import sand3d as s3d
OUTER_RADIUS = 45
INNER_RADIUS = 20
BLOCK_LENGTH = 30
KEY_WIDTH = 6
KEY_DEPTH = 5
KEY_CHAMFER = 5
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_OFFSET = 20
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_SPACING = 15
TOP_FILLET = 0.3

body = s3d.transform(s3d.tube("Annular body", OUTER_RADIUS * 2, INNER_RADIUS * 2, BLOCK_LENGTH), rx=90, y=BLOCK_LENGTH / 2, z=OUTER_RADIUS)
keyway = s3d.box("Keyway cutter", KEY_WIDTH, BLOCK_LENGTH + 2, KEY_DEPTH)
keyway = s3d.at(keyway, x=INNER_RADIUS + KEY_DEPTH / 2, z=OUTER_RADIUS + KEY_DEPTH / 2)
s3d.cut(body, keyway)
s3d.hole(body, MOUNT_HOLE_DIA, on=[(MOUNT_HOLE_OFFSET, 0, OUTER_RADIUS), (-MOUNT_HOLE_OFFSET, 0, OUTER_RADIUS)], depth=OUTER_RADIUS)
rib = s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, BLOCK_LENGTH)
rib = s3d.at(rib, x=OUTER_RADIUS - RIB_HEIGHT / 2, z=OUTER_RADIUS - BLOCK_LENGTH / 4)
rib2 = s3d.copy(rib)
rib2 = s3d.at(rib2, z=OUTER_RADIUS + BLOCK_LENGTH / 4)
s3d.join(body, rib, rib2)
s3d.chamfer(body, TOP_FILLET, edges="all", angle=30)