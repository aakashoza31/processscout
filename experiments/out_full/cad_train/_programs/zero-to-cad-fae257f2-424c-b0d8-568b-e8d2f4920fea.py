import sand3d as s3d

BASE_WIDTH = 70.0
BASE_LENGTH = 60.0
MID_WIDTH = 55.0
MID_LENGTH = 45.0
TOP_WIDTH = 65.0
TOP_LENGTH = 55.0
SECTION_HEIGHT = 20.0
MOUNT_FILLET = 2.0
PORT_RADIUS = 5.0
PORT_DEPTH = 12.0

housing = s3d.loft("Housing",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_LENGTH), z=0),
    s3d.at(s3d.rect(MID_WIDTH, MID_LENGTH), z=SECTION_HEIGHT),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_LENGTH), z=2 * SECTION_HEIGHT))
s3d.chamfer(housing, MOUNT_FILLET, edges="end")
s3d.hole(housing, 2 * PORT_RADIUS, depth=PORT_DEPTH)