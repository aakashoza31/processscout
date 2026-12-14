import sand3d as s3d

BODY_DIAMETER = 80
BODY_LENGTH = 60
WALL_THICKNESS = 5
RIB_HEIGHT = 25
RIB_WIDTH = 20
RIB_THICKNESS = 8
RIB_OVERLAP = 1
POCKET_WIDTH = 30
POCKET_LENGTH = 40
POCKET_DEPTH = 4
POCKET_OFFSET_Y = (RIB_WIDTH / 2) + (POCKET_WIDTH / 2) + 5
THROUGH_HOLE_DIAMETER = 15
CHAMFER_SIZE = 2

body = s3d.cylinder("body", BODY_DIAMETER, BODY_LENGTH)
rib_center_x = BODY_DIAMETER / 2 - RIB_OVERLAP + RIB_THICKNESS / 2
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=rib_center_x, z=(BODY_LENGTH - RIB_HEIGHT) / 2)
s3d.join(body, rib)
pocket_center_x = BODY_DIAMETER / 2 - POCKET_DEPTH / 2
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_LENGTH), x=pocket_center_x, y=POCKET_OFFSET_Y, z=(BODY_LENGTH - POCKET_LENGTH) / 2)
s3d.cut(body, pocket)
s3d.hole(body, THROUGH_HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")