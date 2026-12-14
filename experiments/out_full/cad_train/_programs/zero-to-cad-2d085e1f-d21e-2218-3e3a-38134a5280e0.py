import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 12.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
TAB_LENGTH = 30.0
TAB_THICKNESS = 8.0
TAB_HEIGHT = 6.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 4.0
FILLET_RADIUS = 1.0

base = s3d.at(s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), y=-4.0)
rib = s3d.at(s3d.box("rib", BASE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=-4.0)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_THICKNESS, TAB_HEIGHT), y=30.0)
plate = s3d.join(base, rib, tab)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.Frame((-BASE_LENGTH / 4, -4, RIB_HEIGHT)))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((0, -4, RIB_HEIGHT)), s3d.Frame((HOLE_OFFSET_X, -4, RIB_HEIGHT)), s3d.Frame((-HOLE_OFFSET_X, -4, RIB_HEIGHT)), s3d.Frame((0, HOLE_OFFSET_Y - 4, RIB_HEIGHT)), s3d.Frame((0, -HOLE_OFFSET_Y - 4, RIB_HEIGHT))])