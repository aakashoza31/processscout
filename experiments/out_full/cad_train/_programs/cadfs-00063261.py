import sand3d as s3d

RADIUS = 7.5
ROD_WIDTH = 5.0
ROD_LENGTH = 50.0
BASE_DEPTH = 2.0
RAISED_DEPTH = 3.0
CENTER_DEPTH = 1.0
RAIL_WIDTH = 1.25
RIGHT_X = -10.05
CIRCLE_X = -67.12
CENTER_Y = 30.14

rod_center_x = RIGHT_X - ROD_LENGTH / 2
bbox_center_x = (CIRCLE_X - RADIUS + RIGHT_X) / 2

base = s3d.at(s3d.box("base", ROD_LENGTH, ROD_WIDTH, BASE_DEPTH), x=rod_center_x - bbox_center_x)
round_end = s3d.at(s3d.cylinder("round end", 2 * RADIUS, BASE_DEPTH), x=CIRCLE_X - bbox_center_x)
s3d.join(base, round_end)
shoulders = s3d.at(s3d.box("shoulder", ROD_LENGTH, RAIL_WIDTH, RAISED_DEPTH), x=rod_center_x - bbox_center_x, y=-(RAIL_WIDTH + RAIL_WIDTH / 2), z=BASE_DEPTH)
shoulders2 = s3d.at(s3d.box("shoulder other", ROD_LENGTH, RAIL_WIDTH, RAISED_DEPTH), x=rod_center_x - bbox_center_x, y=RAIL_WIDTH + RAIL_WIDTH / 2, z=BASE_DEPTH)
rib = s3d.at(s3d.box("center rib", ROD_LENGTH, RAIL_WIDTH, CENTER_DEPTH), x=rod_center_x - bbox_center_x, z=BASE_DEPTH)
s3d.join(base, shoulders, shoulders2, rib)
