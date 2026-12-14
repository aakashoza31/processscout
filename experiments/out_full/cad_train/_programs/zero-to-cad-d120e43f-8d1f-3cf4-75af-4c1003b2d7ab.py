import sand3d as s3d

SQUARE_SIDE = 60.0
CIRCLE_DIAMETER = 40.0
CLAMP_LENGTH = 80.0
THROUGH_HOLE_DIAMETER = 12.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0

body = s3d.loft("LoftBody", s3d.at(s3d.rect(SQUARE_SIDE, SQUARE_SIDE), z=0), s3d.at(s3d.circle(CIRCLE_DIAMETER), z=CLAMP_LENGTH))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, CLAMP_LENGTH), y=-(SQUARE_SIDE / 2 + RIB_WIDTH / 2))
rib_pair = [ribs, s3d.at(s3d.copy(ribs), y=SQUARE_SIDE / 2 + RIB_WIDTH / 2)]
s3d.join(body, rib_pair)
s3d.hole(body, THROUGH_HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all", angle=30)