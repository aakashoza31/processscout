import sand3d as s3d

CLAMP_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 30.0
TOP_WIDTH = 35.0
TOP_HEIGHT = 20.0
WALL_THICKNESS = 4.0
CLEARANCE_DIAMETER = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 40.0
NOTCH_DIAMETER = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_LENGTH = 30.0
CHAMFER_DIST = 2.0

body = s3d.loft("Clamp",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), z=0),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=CLAMP_LENGTH))
s3d.chamfer(body, CHAMFER_DIST, edges="all", angle=1.0)
cavity = s3d.loft("Interior cavity",
    s3d.at(s3d.rect(BASE_WIDTH - 2 * WALL_THICKNESS, BASE_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS),
    s3d.at(s3d.rect(TOP_WIDTH - 2 * WALL_THICKNESS, TOP_HEIGHT - 2 * WALL_THICKNESS), z=CLAMP_LENGTH - WALL_THICKNESS))
s3d.chamfer(cavity, CHAMFER_DIST, edges="all", angle=1.0)
s3d.cut(body, cavity)
s3d.hole(body, CLEARANCE_DIAMETER, on=(0, 0))
notch = s3d.at(s3d.cylinder("Notch cutter", NOTCH_DIAMETER, NOTCH_DIAMETER * 2), x=NOTCH_DIAMETER, y=BASE_WIDTH / 2 - WALL_THICKNESS - NOTCH_DIAMETER / 2, z=CLAMP_LENGTH / 2, ry=90)
s3d.cut(body, notch)
rib = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), x=-BASE_WIDTH / 2 + WALL_THICKNESS + RIB_WIDTH / 2)
s3d.join(body, rib)