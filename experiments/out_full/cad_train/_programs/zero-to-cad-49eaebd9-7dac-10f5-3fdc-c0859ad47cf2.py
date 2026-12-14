import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 15.0
POCKET_DIAMETER = 20.0
POCKET_DEPTH = 12.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 12.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_MARGIN = 8.0

corner_x = BLOCK_WIDTH / 2 - MOUNT_HOLE_MARGIN
corner_y = BLOCK_LENGTH / 2 - MOUNT_HOLE_MARGIN
rib_x = BLOCK_WIDTH / 2 - RIB_THICKNESS / 2

base = s3d.at(s3d.box("base", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT), z=BLOCK_HEIGHT/2)
ribs = s3d.at(s3d.box("ribs", RIB_THICKNESS, RIB_HEIGHT, BLOCK_HEIGHT), x=rib_x)
left_rib = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(base, ribs, left_rib)
pocket = s3d.at(s3d.cylinder("pocket tool", POCKET_DIAMETER, POCKET_DEPTH), z=BLOCK_HEIGHT-POCKET_DEPTH/2)
s3d.cut(base, pocket)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2*corner_x, 2*corner_y))
s3d.chamfer(base, CHAMFER_DISTANCE)