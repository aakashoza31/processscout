import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
CHAMFER_SIZE = 0.5
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 3.0
TAB_WIDTH = 10.0
TAB_LENGTH = 15.0
TAB_HEIGHT = PLATE_THICKNESS
POCKET_WIDTH = 20.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 2.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=plate.face("top"))
rib = s3d.tube("rib", OUTER_DIAMETER, OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)
tab = s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT)
tab = s3d.at(tab, x=OUTER_DIAMETER / 2 - TAB_WIDTH / 2, z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, tab)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=plate.face("bottom"))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")