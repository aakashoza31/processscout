import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
CENTRAL_BORE_DIAMETER = 15.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_SPACING = 30.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
CORNER_CUT_DIAMETER = 12.0

body = s3d.box("Part", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_LENGTH)
s3d.hole(body, CORNER_CUT_DIAMETER * 2)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
rib = s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=BLOCK_WIDTH / 2 + RIB_THICKNESS / 2, z=BLOCK_LENGTH - RIB_HEIGHT / 2)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(body, rib, rib_other)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")