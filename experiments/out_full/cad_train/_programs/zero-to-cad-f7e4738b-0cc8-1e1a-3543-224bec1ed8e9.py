import sand3d as s3d

PLATE_LEN = 100.0
PLATE_WID = 40.0
PLATE_THK = 8.0
KEY_WIDTH = 12.0
KEY_DEPTH = 6.0
EDGE_MARGIN = 10.0
HOLE_DIA = 6.0
HOLE_COUNT = 5
CHAMFER_DIST = 1.0
RIB_THK = 4.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 15.0
HOLE_DEPTH = PLATE_THK - 2 * CHAMFER_DIST

plate = s3d.extrude("Plate", s3d.rect(PLATE_LEN, PLATE_WID, chamfer=CHAMFER_DIST), PLATE_THK)
tab_y = PLATE_WID / 2 - EDGE_MARGIN - KEY_DEPTH / 2
keyway = s3d.at(s3d.box("Keyway", KEY_WIDTH, KEY_DEPTH, KEY_DEPTH), y=tab_y)
s3d.cut(plate, keyway)
ribs = s3d.at(s3d.box("Rib", RIB_THK, RIB_HEIGHT, RIB_HEIGHT), on=[s3d.Frame((-RIB_OFFSET, 0, PLATE_THK)), s3d.Frame((RIB_OFFSET, 0, PLATE_THK))])
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, (PLATE_LEN - 2 * EDGE_MARGIN) / (HOLE_COUNT - 1)))