import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
TAB_LENGTH = 20.0
TAB_WIDTH = 30.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_SPACING = 12.0
SLOT_OFFSET_INCREMENT = 5.0
NUM_SLOTS = 4
RIB_THICKNESS = 2.0
RIB_HEIGHT = PLATE_THICKNESS / 2
RIB_LENGTH = PLATE_WIDTH / 3
CHAMFER_DIST = 1.0

body = s3d.box("Result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(body, CHAMFER_DIST, edges="side")
def slot(x, y):
    return s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + 2 * PLATE_THICKNESS), x=x, y=y, z=-PLATE_THICKNESS)
cutters = [slot(-34.0, -22.0), slot(-22.0, -17.0), slot(-10.0, -12.0), slot(2.0, -7.0)]
s3d.cut(body, *cutters)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), x=PLATE_LENGTH / 2 - RIB_THICKNESS / 2 + RIB_LENGTH / 2, z=PLATE_THICKNESS / 4)
rib2 = s3d.at(s3d.copy(rib), x=-(PLATE_LENGTH / 2 - RIB_THICKNESS / 2 + RIB_LENGTH / 2))
s3d.join(body, rib, rib2)