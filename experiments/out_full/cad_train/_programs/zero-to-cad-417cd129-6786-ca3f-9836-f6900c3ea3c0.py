import sand3d as s3d
BACK_WIDTH = 80
BACK_HEIGHT = 60
FRONT_WIDTH = 80
FRONT_HEIGHT = 25
FRONT_HEIGHT_OFFSET = 0
FRONT_ANGLE = 5
THICKNESS = 8
EDGE_CHAMFER = 1.0
RIB_WIDTH = 30
RIB_HEIGHT = 20
RIB_THICKNESS = 6
ROWS = 2
COLS = 3
SPACING_X = 30
SPACING_Y = 20
DIAMETER = 4.5
CSK_DIAMETER = 8.0
CSK_ANGLE = 90
DEPTH = 6

rear = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), y=1, z=30, rx=90)
front = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), y=-7, z=30, rx=90)
body = s3d.loft("wall_mount_body", rear, front)
s3d.chamfer(body, EDGE_CHAMFER, edges="all")
rib = s3d.at(s3d.box("rear_rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=4, z=30)
s3d.join(body, rib)
